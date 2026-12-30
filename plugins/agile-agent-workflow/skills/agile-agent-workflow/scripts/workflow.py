#!/usr/bin/env python3
"""Helper for the agile-agent-workflow skill.

Keeps task bookkeeping for AI coding agents honest: one task record, branch, Git worktree,
owner and file scope per task, evidence-based closing and a lean Markdown policy.
Python standard library and Git only. Linux and macOS; on Windows use WSL (native is experimental).
"""

import argparse
from contextlib import contextmanager
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile
import time
import unicodedata

try:
    import fcntl
except ImportError:  # pragma: no cover - native Windows
    fcntl = None
    import msvcrt

__version__ = "2.11.0"

SKILL_NAME = "agile-agent-workflow"
LEGACY_SKILL_NAME = "agile-software-delivery"
# New repositories keep the policy beside the shared skill copy in `.agents/`; `.codex/` is the 0.x layout.
POLICY_PATHS = (".agents/workflow-policy.json", ".codex/workflow-policy.json")
# Vendored copies of this skill: Markdown inside them is package content, not project documentation.
VENDORED_DIRS = tuple(root + "/skills/" + name for root in (".agents", ".codex", ".claude")
                      for name in (SKILL_NAME, LEGACY_SKILL_NAME))
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}\Z")
KIND = re.compile(r"[a-z0-9][a-z0-9_-]{0,31}\Z")
OPEN = ("backlog", "ready", "in_progress", "blocked", "review")
TERMINAL = ("done", "cancelled", "released")
LANGUAGES = ("en", "vi")
DEFAULT_KINDS = ("feature", "fix", "hotfix", "chore", "spike")
# Ignored files that pruning may delete together with a closed worktree (rebuildable output only).
DEFAULT_DISPOSABLE = ("node_modules", "dist", "dist-ssr", "build", "target", "out", "coverage", "__pycache__",
                      ".pytest_cache", ".mypy_cache", ".ruff_cache", ".tox", ".nox", ".venv", "venv", ".gradle",
                      ".vite", ".next", ".nuxt", ".svelte-kit", ".turbo", ".parcel-cache", ".angular",
                      ".dart_tool", ".cache", ".nyc_output")
# Home directories, WSL drive mounts, `~/` and Windows drive paths. Inside URLs (`https://host/home/...`) the
# directory follows a host name, and a drive letter follows the scheme, so neither counts as a local path.
PERSONAL_PATH = re.compile(r"(?<![\w.-])(?:/home/|/Users/|/mnt/[a-z]/)|(?<![\w/])~/|(?<!\w)[A-Za-z]:[\\/](?!/)")
PLACEHOLDER = "TODO(agile)"
CHECKED = re.compile(r"^[ \t]*(?:[-*+]|\d+[.)]) \[[xX]\][ \t]+\S", re.M)
UNCHECKED = re.compile(r"^[ \t]*(?:[-*+]|\d+[.)]) \[ \]", re.M)
FENCE = re.compile(r"^[ \t]*(```|~~~)[^\n]*\n.*?^[ \t]*\1[^\n]*$", re.M | re.S)
REQUIRED_FIELDS = ("id", "title", "owner", "branch", "target", "status", "scope", "depends_on",
                   "validation", "architecture")
MAX_EVENTS = 50

# The project policy can add sensitive paths to these defaults.
MODES = ("LIGHT", "STANDARD", "STRICT")
STRICT_FIELDS = ("risks", "rollout", "rollback")
STRICT_PATHS = ("**/migrations/**", "**/db/migration/**", "**/security/**", "**/auth/**",
                "**/*Security*", "**/*Auth*")
STANDARD_PATHS = ("**/pom.xml", "**/build.gradle", "**/build.gradle.kts", "**/package.json", "**/Cargo.toml",
                  "**/go.mod", "**/Dockerfile", "**/docker-compose*.yml", "**/docker-compose*.yaml",
                  ".github/workflows/**", "**/*.tf", "**/config/**", "**/controllers/**", "**/controller/**",
                  "**/consumers/**", "**/consumer/**", "**/providers/**", "**/provider/**", "**/*Lock*")
BUILTIN_SECRET_PATTERNS = (
    ("private-key", r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    (
        "bearer-credential",
        r"(?i)\bauthorization\s*[:=]\s*bearer\s+[A-Za-z0-9._~+/=-]{16,}",
    ),
    (
        "jwt-credential",
        r"\beyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{16,}\b",
    ),
    (
        "credential-in-url",
        r"(?i)\b(?:https?|postgres(?:ql)?|redis)://[^/\s:@]+:[^/\s@]+@",
    ),
    ("aws-access-key", r"\bAKIA[0-9A-Z]{16}\b"),
    (
        "github-token",
        r"\b(?:ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b",
    ),
)
CREDENTIALS = [(name, re.compile(pattern)) for name, pattern in BUILTIN_SECRET_PATTERNS]

MESSAGES = {
    "dd_owner": ("Domain Discovery requires the assigned BA on a new MVP task in progress.",
                 "Domain Discovery cần BA phụ trách công việc MVP mới đang thực hiện."),
    "dd_first": ("Keep proposal and delivery fields as registered until BA runs domain-discovery.",
                 "Giữ nguyên các mục đề xuất và bàn giao như lúc đăng ký đến khi BA chạy domain-discovery."),
    "dd_stale": ("Domain Discovery missing or changed. Return to BA to run domain-discovery before scope selection.",
                 "Domain Discovery thiếu hoặc đã đổi. BA cần chạy domain-discovery trước khi chọn phạm vi."),
    "br_owner": ("Business Review requires the assigned SA on a new milestone task.",
                 "Business Review cần SA đang phụ trách một công việc có mốc tạo từ bản mới."),
    "br_pass": ("Business Review missing or stale. SA must run business-review --decision PASS for this scope.",
                "Business Review thiếu hoặc hết hiệu lực. SA cần chạy business-review --decision PASS cho phạm vi này."),
    "br_args": ("Provide a one-line reason. Only RETURN requires --to-owner for the receiving BA.",
                "Ghi lý do trên một dòng. Chỉ RETURN cần --to-owner của BA nhận lại."),
    "br_trace": ("{field} needs an explanation and valid AC IDs linked to {source}.",
                 "{field} cần giải thích và mã AC hợp lệ đối chiếu với {source}."),
    "br_status": ("Business Review: {decision}", "Business Review: {decision}"),
    "delivery_bad": ("Invalid milestone or role. Use MVP/UAT/PROD and BA/SA/DEV/QC.",
                     "Mốc hoặc vai trò không hợp lệ. Dùng MVP/UAT/PROD và BA/SA/DEV/QC."),
    "delivery_step": ("Invalid role transition. Follow BA → SA → DEV → QC or return with --reason.",
                      "Sai thứ tự. Theo BA → SA → DEV → QC hoặc trả về bước trước kèm --reason."),
    "delivery_fields": ("Complete each section once with evidence: {fields}.",
                        "Điền bằng chứng vào từng mục, mỗi mục đúng một lần: {fields}."),
    "delivery_blocked": ("Resolve the BLOCKER or narrow the slice before proceeding.",
                         "Giải quyết BLOCKER hoặc thu hẹp phạm vi trước khi làm tiếp."),
    "delivery_ac": ("BA.criteria needs distinct '- [ ] AC-1 ...' lines for success and failure.",
                    "BA.criteria cần các dòng '- [ ] AC-1 ...' có mã riêng cho luồng thành công và lỗi."),
    "delivery_early": ("Leave BA criteria unchecked until QC verifies the current delivery.",
                       "Để trống ô tiêu chí của BA cho tới khi QC kiểm tra phiên bản hiện tại."),
    "delivery_validation": ("Record a named passing check with PASS in validation.",
                            "Ghi tên phép kiểm tra và kết quả PASS vào validation."),
    "delivery_trace": ("{field} must cover exactly the BA criteria: {ids}.",
                       "{field} phải bao phủ đúng các tiêu chí của BA: {ids}."),
    "delivery_qc": ("QC.results needs one '- AC-1 PASS observed result' per criterion.",
                    "QC.results cần một dòng '- AC-1 PASS kết quả thực tế' cho mỗi tiêu chí."),
    "delivery_changed": ("Earlier evidence changed. Return to {role} with handoff --to-role {role} --reason ...",
                         "Bằng chứng đã thay đổi. Trả về {role} bằng handoff --to-role {role} --reason ..."),
    "delivery_status": ("Milestone: {milestone} · Role: {role}", "Mốc: {milestone} · Vai trò: {role}"),
    "bad_mode": ("Use LIGHT, STANDARD or STRICT for mode.", "Mức kiểm tra phải là LIGHT, STANDARD hoặc STRICT."),
    "mode_info": ("Effective mode: {mode}", "Mức kiểm tra áp dụng: {mode}"),
    "mode_reason": ("Risk-sensitive paths: {paths}", "Đường dẫn cần kiểm tra kỹ: {paths}"),
    "strict_evidence": ("STRICT requires evidence in the task header: {fields}.",
                        "Mức STRICT cần bổ sung bằng chứng trong phần đầu hồ sơ: {fields}."),
    "strict_result": ("STRICT needs a named check with a PASS result. Resolve failures before closing.",
                      "Mức STRICT cần tên phép kiểm tra kèm kết quả PASS. Xử lý lỗi trước khi đóng."),
    "late_risk": ("The change now needs {mode} evidence. Keep the reservation and review the new diff.",
                  "Thay đổi hiện cần bằng chứng mức {mode}. Giữ khóa và kiểm tra phần mã mới."),
    "secret": ("Possible credential ({kind}) in {path}. Remove it before continuing.",
               "Có dấu hiệu chứa thông tin xác thực ({kind}) trong {path}. Hãy xóa trước khi tiếp tục."),
    "pr_risks": ("Risk and mitigation", "Rủi ro và cách giảm thiểu"),
    "pr_rollout": ("Rollout and verification", "Triển khai và xác minh"),
    "pr_rollback": ("Rollback", "Khôi phục"),
    "git_failed": ("Git command failed: {command}", "Lệnh Git không thành công: {command}"),
    "bad_id": ("IDs and owners use letters, digits, '.', '_' or '-', start with a letter or digit and have at "
               "most 64 characters: {value}",
               "ID/owner chỉ dùng chữ, số, '.', '_' hoặc '-', bắt đầu bằng chữ/số, tối đa 64 ký tự: {value}"),
    "bad_scope": ("A scope is a concrete relative file or directory without globs, '..', '.git' or '.local': "
                  "{value}",
                  "Scope phải là file/thư mục tương đối cụ thể, không glob, '..', '.git' hoặc '.local': {value}"),
    "frontmatter_required": ("A task record needs front matter between '---' lines, one JSON value per line.",
                             "Hồ sơ task cần frontmatter giữa hai dòng '---', mỗi dòng một giá trị JSON."),
    "frontmatter_line": ("Invalid or duplicate front matter line: {line}",
                         "Dòng frontmatter không hợp lệ hoặc trùng trường: {line}"),
    "frontmatter_json": ("Front matter value of '{key}' is not valid JSON.",
                         "Giá trị frontmatter '{key}' không phải JSON hợp lệ."),
    "metadata_missing": ("Task record lacks required fields: {fields}", "Hồ sơ task thiếu trường bắt buộc: {fields}"),
    "metadata_string": ("Task field '{key}' must be a string.", "Trường '{key}' của task phải là chuỗi."),
    "metadata_list": ("Task field '{key}' must be a list of strings.",
                      "Trường '{key}' của task phải là danh sách chuỗi."),
    "status_open_only": ("Only open tasks are stored ({statuses}); summarize finished work and delete the record.",
                         "Chỉ lưu task đang mở ({statuses}); task xong phải được tổng hợp rồi xóa hồ sơ."),
    "title_branch_target": ("A task record needs a title, branch and target.",
                            "Hồ sơ task cần title, branch và target."),
    "owner_required": ("A task in progress needs an owner.", "Task đang thực hiện cần owner."),
    "scope_required": ("A task needs at least one scope path.", "Task cần ít nhất một scope."),
    "policy_missing": ("No workflow policy ({paths}). Bootstrap the repository first with scripts/init.py.",
                       "Không có policy workflow ({paths}). Bootstrap repo trước bằng scripts/init.py."),
    "policy_missing_snapshot": ("The checked snapshot has no workflow policy ({paths}).",
                                "Snapshot đang kiểm tra không có policy workflow ({paths})."),
    "policy_json": ("Policy {path} is not valid JSON: {error}", "Policy {path} không phải JSON hợp lệ: {error}"),
    "policy_invalid": ("Policy {path}: {problem}", "Policy {path}: {problem}"),
    "registry_invalid": ("The registry is invalid and was left untouched for inspection: {path}",
                         "Registry không hợp lệ; giữ nguyên để kiểm tra: {path}"),
    "lock_busy": ("Another agent is updating the registry (waited {seconds}s); retry when it finishes.",
                  "Một agent khác đang cập nhật registry (đã chờ {seconds} giây); thử lại sau."),
    "task_unknown": ("Task {id} is not registered in this clone.", "Task {id} chưa được đăng ký trong clone này."),
    "owner_mismatch": ("Owner does not match; hand the task off after the previous writer stops.",
                       "Owner không khớp; phải handoff sau khi agent cũ dừng ghi."),
    "task_terminal": ("Task {id} is already {status}; use a new ID for new work.",
                      "Task {id} đã ở trạng thái {status}; dùng ID mới cho phần việc mới."),
    "wrong_worktree": ("This is not the task's worktree; run from {path} or pass --repo.",
                       "Không phải worktree của task; chạy tại {path} hoặc truyền --repo."),
    "wrong_branch": ("The worktree is not on the task branch {branch}.",
                     "Worktree không ở branch của task {branch}."),
    "metadata_differs": ("The task record differs from the registry in '{key}'; check the assignment instead of "
                         "overwriting it.",
                         "Metadata khác registry ở '{key}'; kiểm tra phân công, không tự ghi đè."),
    "title_required": ("A task needs a non-empty title.", "Task cần tiêu đề có nội dung."),
    "target_named": ("The target must be a named local or remote-tracking branch; pass --target when the base is "
                     "a commit.",
                     "Target phải là branch có tên (local hoặc remote-tracking); base là commit thì cần --target."),
    "dependency_open": ("Dependency {id} is not closed as integrated yet.",
                        "Dependency {id} chưa được đóng sau khi tích hợp."),
    "dependency_base": ("The base does not contain dependency {id}.", "Base chưa chứa dependency {id}."),
    "adopt_base": ("The base is not an ancestor of the adopted branch; pass the real base commit.",
                   "Base không phải tổ tiên của branch đang nhận; chọn đúng commit nền."),
    "adopt_fork": ("--base must be where the branch left the target or older (see `git merge-base HEAD {target}`), "
                   "so every commit of the branch is checked against the scope.",
                   "--base phải là điểm branch tách khỏi target hoặc cũ hơn (xem `git merge-base HEAD {target}`) "
                   "để mọi commit của branch đều được kiểm scope."),
    "base_policy": ("The base has no workflow policy; commit the workflow to the base branch first.",
                    "Base chưa chứa policy workflow; commit bộ workflow vào branch nền trước."),
    "detached": ("Cannot adopt a detached HEAD.", "Không nhận task trên detached HEAD."),
    "self_target": ("The task branch cannot be its own integration target.",
                    "Branch task không được tự làm target tích hợp."),
    "kind_invalid": ("Branch kind '{kind}' is not allowed by the policy; use one of: {kinds}.",
                     "Loại branch '{kind}' không được policy cho phép; dùng một trong: {kinds}."),
    "branch_invalid": ("'{branch}' is not a valid Git branch name.", "'{branch}' không phải tên branch Git hợp lệ."),
    "id_used": ("ID {id} already exists; IDs are never reused (case-insensitive).",
                "ID {id} đã tồn tại; ID không được dùng lại (không phân biệt hoa thường)."),
    "owner_busy": ("Owner {owner} is writing task {id}; use another agent or finish/hand off first.",
                   "Owner {owner} đang ghi task {id}; dùng agent khác hoặc hoàn tất/handoff trước."),
    "branch_taken": ("Branch {branch} belongs to task {id}.", "Branch {branch} đã thuộc task {id}."),
    "shared_exact": ("--shared-path requires an exact --scope entry: {path}",
                     "--shared-path cần trùng chính xác với một mục --scope: {path}"),
    "shared_directory": ("Remove the enclosing directory scope for the shared file: {path}",
                         "Bỏ phạm vi thư mục bao trùm tệp chia sẻ: {path}"),
    "shared_file": ("--shared-path must name a tracked regular file in the base commit: {path}",
                    "--shared-path phải là tệp thường đã có trong bản Git nền: {path}"),
    "shared_invalid": ("shared_paths must contain sorted, unique, normalized paths.",
                       "shared_paths phải chứa đường dẫn chuẩn hóa, có thứ tự và không trùng lặp."),
    "unsafe_path": ("Unsafe managed path: {path}", "Đường dẫn quản lý không an toàn: {path}"),
    "worktree_mismatch": ("Worktree moved, locked or reused. Check git worktree list --porcelain.",
                          "Thư mục làm việc đã di chuyển, bị khóa hoặc dùng lại. Kiểm tra git worktree list --porcelain."),
    "worktree_present": ("The worktree still exists. Hand off or finish the task there.",
                         "Thư mục làm việc vẫn còn. Hãy bàn giao hoặc hoàn tất công việc tại đó."),
    "missing_proof": ("Cannot prove integration from the retained branch. Ownership is kept.",
                      "Chưa đủ bằng chứng tích hợp từ nhánh còn lại. Giữ nguyên quyền phụ trách."),
    "invalid_base": ("Invalid base commit ID.", "Mã bản Git nền không hợp lệ."),
    "scope_taken": ("Scope held by task {id}: {paths}", "Scope đang được task {id} giữ: {paths}"),
    "worktree_taken": ("The worktree already belongs to another task.", "Worktree đã thuộc task khác."),
    "path_exists": ("The worktree path already exists: {path}", "Đường dẫn worktree đã tồn tại: {path}"),
    "symlink_path": ("Refusing to create a worktree through a symlink.", "Không tạo worktree qua symlink."),
    "ignore_needed": ("Add {pattern} to .gitignore first.", "Cần ignore {pattern} trong .gitignore trước."),
    "branch_exists": ("Branch {branch} already exists; use adopt inside its worktree.",
                      "Branch {branch} đã tồn tại; dùng adopt trong worktree của nó."),
    "branch_remote": ("Branch {branch} already exists on remote {remote}; another clone may own this task. "
                      "Coordinate first, then adopt it.",
                      "Branch {branch} đã có trên remote {remote}; clone khác có thể đang giữ task. "
                      "Thống nhất owner rồi dùng adopt."),
    "base_task_busy": ("The task on the base already has a writer or is in progress; use the assigned worktree.",
                       "Task trên base đã có writer hoặc đang làm; dùng worktree đã phân công."),
    "base_task_differs": ("The task on the base differs in '{key}'.", "Task trên base có metadata khác: {key}."),
    "adopt_differs": ("The existing task record differs in '{key}'; do not take ownership by editing it.",
                      "Task đã có metadata khác: {key}; không tự chiếm quyền."),
    "outside_scope": ("Changes outside the task scope: {paths}", "Thay đổi ngoài scope: {paths}"),
    "overview_missing": ("Missing architecture overview: {path}", "Thiếu kiến trúc tổng quan: {path}"),
    "required_missing": ("Missing required Markdown file: {path}", "Thiếu file Markdown bắt buộc: {path}"),
    "markdown_outside": ("Markdown outside the policy: {path}", "Markdown ngoài chính sách: {path}"),
    "personal_path": ("Markdown contains a personal or absolute local path: {path}",
                      "Markdown chứa đường dẫn cá nhân/tuyệt đối: {path}"),
    "forbidden_content": ("Markdown matches forbidden pattern {pattern}: {path}",
                          "Markdown khớp mẫu bị cấm {pattern}: {path}"),
    "task_filename": ("File name does not match the task ID: {path}", "Tên file không khớp task ID: {path}"),
    "shared_branch": ("Two task records use the same branch: {path}", "Hai task dùng chung branch: {path}"),
    "owner_many": ("One owner is writing several tasks: {path}", "Một owner đang ghi nhiều task: {path}"),
    "task_invalid": ("{path}: {error}", "{path}: {error}"),
    "blob_missing": ("Cannot read {path} from the snapshot.", "Không đọc được {path} từ snapshot."),
    "already_closing": ("Task {id} is already closing; commit, integrate, then run close or sync.",
                        "Task {id} đang đóng; commit, tích hợp rồi chạy close hoặc sync."),
    "document_missing": ("Task record not found: {path}", "Không thấy hồ sơ task: {path}"),
    "needs_review": ("Only a task in status 'review' can be prepared for closing.",
                     "Chỉ chuẩn bị đóng task đã chuyển sang review."),
    "criteria_incomplete": ("Acceptance criteria are missing or not all checked.",
                            "Acceptance criteria còn thiếu hoặc chưa đạt."),
    "placeholders_left": ("The task record still contains {marker} placeholders.",
                          "Hồ sơ task còn placeholder {marker}."),
    "validation_missing": ("Validation commands and results are missing.", "Thiếu lệnh và kết quả kiểm chứng."),
    "architecture_format": ("'architecture' must be 'updated: <what>' or 'unchanged: <why>'.",
                            "Architecture cần 'updated: <nội dung>' hoặc 'unchanged: <lý do>'."),
    "architecture_no_change": ("'architecture' says updated but nothing changed under {path}.",
                               "Architecture ghi updated nhưng {path} chưa có thay đổi."),
    "prepare_first": ("Run prepare-close first.", "Phải prepare-close trước."),
    "worktree_dirty": ("The worktree has uncommitted changes; commit them before closing.",
                       "Worktree còn thay đổi chưa commit; chưa được đóng."),
    "not_integrated": ("HEAD is not in the target yet; ownership is kept. For squash/rebase merges use "
                       "--merged-as <commit>.",
                       "Commit chưa nằm trong branch đích; vẫn giữ ownership. Merge kiểu squash/rebase thì dùng "
                       "--merged-as <commit>."),
    "document_on_ref": ("The task record still exists on {ref}.", "Hồ sơ task vẫn còn trên {ref}."),
    "merged_as_off_target": ("Commit {commit} is not on target {target}.",
                             "Commit {commit} không nằm trên target {target}."),
    "merged_as_mismatch": ("The task's files at {commit} differ from the task HEAD; verify the patch manually and "
                           "add --manual to record a manual integration.",
                           "File của task tại {commit} khác HEAD của task; đối chiếu patch thủ công rồi thêm "
                           "--manual để ghi nhận tích hợp thủ công."),
    "manual_needs_commit": ("--manual requires --merged-as <commit>.", "--manual cần đi cùng --merged-as <commit>."),
    "reason_required": ("--reason must not be empty.", "--reason không được để trống."),
    "handoff_closing": ("The task is closing; finish integration before changing owner.",
                        "Task đang đóng; hoàn tất tích hợp trước khi đổi owner."),
    "id_owner_pair": ("--id and --owner must be given together.", "--id và --owner phải đi cùng nhau."),
    "check_ok": ("OK: Markdown policy.", "OK: chính sách Markdown."),
    "check_ok_task": ("OK: Markdown policy, ownership and scope.", "OK: chính sách Markdown, ownership và scope."),
    "error": ("Error: ", "Lỗi: "),
    "warning": ("Warning: ", "Cảnh báo: "),
    "fetch_timeout": ("Fetch timed out after 120s. Sync stopped.", "Tải dữ liệu quá 120 giây. Đã dừng đồng bộ."),
    "fetch_failed": ("Fetch failed. Sync stopped: {error}", "Đã dừng đồng bộ do lỗi tải dữ liệu: {error}"),
    "sync_skipped": ("{id}: skipped, {error}", "{id}: bỏ qua, {error}"),
    "sync_missing_worktree": ("{id}: the worktree is missing; ownership is kept, verify before recovering.",
                              "{id}: thiếu worktree; ownership vẫn được giữ, xác minh trước khi khôi phục."),
    "sync_target_gone": ("target {target} no longer exists; verify where it was integrated and resolve manually.",
                         "target {target} không còn tồn tại; xác minh nơi đã tích hợp rồi xử lý thủ công."),
    "sync_merged_open": ("{id}: commits reached the target but the task was not prepare-closed; its record may "
                         "still be on the target.",
                         "{id}: commit đã vào target nhưng task chưa prepare-close; hồ sơ task có thể còn trên "
                         "target."),
    "sync_close_failed": ("{id}: kept, close failed: {error}", "{id}: giữ task, chưa close được: {error}"),
    "ff_diverged": ("{branch} diverged from {upstream}; not fast-forwarded, sync it manually.",
                    "{branch} lệch với {upstream}; không fast-forward, cần đồng bộ thủ công."),
    "ff_dirty": ("{branch} is checked out in a worktree with changes; fast-forward skipped.",
                 "{branch} đang checkout tại worktree có thay đổi; bỏ qua fast-forward."),
    "ff_failed": ("fast-forward of {branch} failed: {error}", "fast-forward {branch} lỗi: {error}"),
    "pending_squash": ("the task's files already match the target but the history differs (squash/rebase?); "
                       "enable integration.detect_squash or run close --merged-as <commit>.",
                       "file của task đã khớp target nhưng khác lịch sử (squash/rebase?); bật "
                       "integration.detect_squash hoặc chạy close --merged-as <commit>."),
    "pending_branch": ("branch {branch} is not pushed (or has no upstream); push it and open a PR/MR into "
                       "{target}.",
                       "chưa push branch {branch} (hoặc chưa đặt upstream); push rồi tạo PR/MR vào {target}."),
    "pending_deleted": ("{upstream} was deleted but the target does not contain the local HEAD; check the PR/MR "
                        "(squash/rebase?) and resolve manually.",
                        "{upstream} đã bị xóa nhưng target chưa chứa HEAD local; kiểm tra PR/MR (squash/rebase?) "
                        "rồi xử lý thủ công."),
    "pending_unpushed": ("{count} local commit(s) not pushed to {upstream}.",
                         "local còn {count} commit chưa push lên {upstream}."),
    "pending_merge": ("waiting for the PR/MR from {upstream} to be merged into {target}.",
                      "chờ merge PR/MR từ {upstream} vào {target}."),
    "prune_kept": ("{id}: worktree kept because it holds local files or changes: {files}",
                   "{id}: giữ worktree vì còn file hoặc thay đổi local: {files}"),
    "prune_off_branch": ("{id}: worktree kept because it is not on branch {branch} (detached or switched); "
                         "check it before removing.",
                         "{id}: giữ worktree vì không ở branch {branch} (detached hoặc đã đổi branch); kiểm tra "
                         "trước khi xóa."),
    "prune_failed": ("{id}: worktree remove failed: {error}", "{id}: worktree remove lỗi: {error}"),
    "prune_branch_kept": ("{id}: branch {branch} kept (git branch -d refused); delete it yourself after checking.",
                          "{id}: giữ branch {branch} (git branch -d từ chối); tự xóa sau khi kiểm tra."),
    "review_exists": ("Review worktree {id} already exists.", "Review worktree {id} đã tồn tại."),
    "review_changed": ("The review checkout moved or contains a new commit. Preserve it before cleanup.",
                       "Thư mục đánh giá đã di chuyển hoặc có bản lưu mới. Hãy bảo toàn trước khi dọn."),
    "review_unknown": ("Review worktree {id} is not registered.", "Review worktree {id} chưa được đăng ký."),
    "review_dirty": ("The review worktree was kept because it holds local files or changes: {error}",
                     "Giữ review worktree vì còn file hoặc thay đổi local: {error}"),
    "pr_validation": ("Validation", "Kiểm chứng"),
    "pr_architecture": ("Architecture", "Kiến trúc"),
    "pr_footer": ("Task `{id}` · branch `{branch}` → `{target}`", "Task `{id}` · branch `{branch}` → `{target}`"),
}

# Product milestones describe the evidence needed for this increment. Risk remains a separate floor.
MILESTONES = ("MVP", "UAT", "PROD")
ROLES = ("BA", "SA", "DEV", "QC")
# Stable headings double as field identifiers. Each prompt has an English and a Vietnamese version.
DELIVERY = {
    "BA.problem": (
        "What did the customer actually say? Who struggles today, why, and what observable result matters?",
        "Khách thực sự yêu cầu gì? Ai đang gặp khó ở bước nào, vì sao và kết quả nào cho thấy đã giải quyết?"),
    "BA.scope": (
        "Map the full journey. Pick one end-to-end slice, exclusions and the next backlog item with reasons.",
        "Vẽ luồng tổng thể. Chọn phần làm được từ đầu đến cuối, ghi phần loại trừ và việc tiếp theo kèm lý do."),
    "BA.decisions": (
        "Separate facts and sources, assumptions, alternatives and open questions with impact, owner and recommendation.",
        "Tách dữ kiện có nguồn, giả định, phương án và câu hỏi còn mở kèm tác động, người quyết định và đề xuất."),
    "BA.flow": (
        "Show the trigger, actors, state changes, handoffs, failure and how a user recovers.",
        "Nêu sự kiện bắt đầu, vai trò, chuyển trạng thái, bàn giao, lỗi và cách người dùng xử lý tiếp."),
    "BA.rules": (
        "Give a concrete rule and counterexample. Who may do what to whose data? What must remain true?",
        "Nêu quy tắc và phản ví dụ. Ai được làm gì trên dữ liệu của ai? Điều gì phải luôn đúng?"),
    "BA.mock": (
        "Link or sketch only the disputed interaction and its failure state, or explain why no mock is useful.",
        "Phác nhanh thao tác cần làm rõ và trạng thái lỗi, dẫn tới bản phác hoặc giải thích vì sao không cần mock."),
    "SA.review": (
        "Challenge the BA's most consequential assumption with a concrete failure. Resolve or return it.",
        "Dùng tình huống cụ thể để phản biện giả định quan trọng nhất của BA. Ghi cách xử lý hoặc trả lại BA."),
    "SA.design": (
        "Trace the existing system, boundary, contract, data owner and failure path. Compare a simpler alternative.",
        "Đối chiếu hệ thống hiện tại, ranh giới, hợp đồng, nơi quản lý dữ liệu và nhánh lỗi. So sánh cách đơn giản hơn."),
    "SA.checks": (
        "Map each AC-ID to its enforcement point, measurable check, risks and implementation order.",
        "Chỉ rõ từng mã AC được bảo đảm ở đâu, kiểm tra thế nào, rủi ro và thứ tự triển khai."),
    "DEV.changes": (
        "Map each AC-ID to changed paths, tests and actual observations. Flag deviations.",
        "Đối chiếu từng mã AC với tệp đã sửa, kiểm thử và kết quả thực tế. Ghi mọi sai lệch."),
    "QC.review": (
        "Try an independent counterexample, check regression and report actual outcomes and residual risk.",
        "Thử một phản ví dụ độc lập, kiểm tra hồi quy và ghi kết quả thực tế cùng rủi ro còn lại."),
}
# These fields are added only to new assignments. 2.1 reservations keep their original digests.
BUSINESS_FIELDS = {
    "BA.start": (
        "Cite AC IDs. Start without prepared data. Who supplies and verifies the first usable input?",
        "Dẫn mã AC. Khi chưa có dữ liệu chuẩn bị sẵn, ai tạo và kiểm chứng đầu vào đầu tiên?"),
    "BA.cycle": (
        "Cite AC IDs. Trace one useful outcome, its correction or recovery and what survives the next visit.",
        "Dẫn mã AC. Theo một kết quả có ích đến lúc sửa sai hoặc phục hồi và khi người dùng quay lại."),
    "BA.boundary": (
        "Separate the product promise, experiment, manual steps, exclusions and decisions still owned by the customer.",
        "Tách giá trị sản phẩm, phần thử nghiệm, bước thủ công, phần hoãn và việc cần khách quyết định."),
    "SA.start": (
        "Cite an AC from BA.start. Walk through first use independently and challenge any hidden prerequisite.",
        "Dẫn AC từ BA.start. Tự thử trên lý thuyết lần dùng đầu và chỉ rõ tiền đề nào dễ bị bỏ sót."),
    "SA.cycle": (
        "Cite an AC from BA.cycle. Check the outcome after a return visit, interruption or correction.",
        "Dẫn AC từ BA.cycle. Đối chiếu kết quả sau khi quay lại, gián đoạn hoặc sửa sai."),
    "SA.counterexample": (
        "Cite AC IDs. Describe a wrong outcome that could pass a weak check and the observation that exposes it.",
        "Dẫn mã AC. Nêu kết quả sai vẫn có thể lọt qua kiểm tra yếu và cách quan sát để phát hiện."),
    "QC.business": (
        "Replay SA.counterexample. Cite its AC IDs, concrete inputs, actual outcome and the distinguishing observation.",
        "Thử lại SA.counterexample. Ghi các mã AC liên quan, đầu vào, kết quả thật và dấu hiệu phân biệt."),
}
# Domain Discovery is a BA checkpoint, never a fifth role. Only new MVP reservations opt in.
DISCOVERY = {
    "BA.brief": (
        "Quote the original customer request verbatim.",
        "Ghi nguyên văn yêu cầu ban đầu của khách."),
    "BA.knowledge": (
        "Separate sourced facts, inferences, working assumptions and decisions only the customer can confirm.",
        "Tách dữ kiện có nguồn, suy luận, giả định tạm thời và quyết định cần khách xác nhận."),
    "BA.goals": (
        "For each plausible goal give the beneficiary, current pain and observable outcome. Explore two if unclear.",
        "Với từng mục tiêu, nêu người hưởng lợi, vấn đề hiện tại và kết quả quan sát được. Nếu mơ hồ, nêu ít nhất hai."),
    "BA.journey": (
        "Trace empty start through value to return or completion. Who creates, verifies, uses, corrects and arbitrates?",
        "Từ lúc trống đến khi có giá trị và quay lại hoặc hoàn tất, ai tạo, kiểm tra, dùng, sửa và phân xử?"),
    "BA.domain": (
        "Map concepts, relationships, lifecycle, sources, authority and domain rules across the service.",
        "Mô tả khái niệm, quan hệ, vòng đời, nguồn dữ liệu, thẩm quyền và quy tắc đặc thù của toàn bộ dịch vụ."),
    "BA.example": (
        "Walk through one concrete case and the rule determining its outcome.",
        "Minh họa một tình huống cụ thể và quy tắc quyết định kết quả."),
    "BA.exception": (
        "Change a single condition. Why must this similar case end differently? What damage would a wrong model cause?",
        "Đổi một điều kiện. Vì sao trường hợp gần giống phải xử lý khác? Mô hình sai gây hậu quả gì?"),
    "BA.capabilities": (
        "Map the needs across the journey to capabilities, including dependencies and manual work.",
        "Từ nhu cầu suốt hành trình, nêu năng lực cần có, các phụ thuộc và công việc thủ công."),
    "BA.optionA": (
        "Describe a possible MVP by value, risk to test, effort, reversibility and dependencies.",
        "Mô tả một phương án MVP theo giá trị, rủi ro cần thử, chi phí, khả năng đảo ngược và phụ thuộc."),
    "BA.optionB": (
        "Compare a competing MVP on the same five dimensions. Leave the choice open.",
        "So sánh một phương án MVP khác theo cùng năm yếu tố. Chưa chọn phương án."),
    "BA.signals": (
        "What observations would favor one option over the other? How could you obtain them?",
        "Dữ kiện nào sẽ làm thay đổi lựa chọn giữa các phương án? Thu thập bằng cách nào?"),
}
DISCOVERY_REVIEW = {
    "SA.discovery": (
        "Compare the brief, discovery and chosen goal independently. Test a pivotal assumption and explain the impact if false.",
        "Tự đối chiếu đề bài, bản khám phá và mục tiêu đã chọn. Nêu cách thử giả định then chốt và hệ quả nếu sai."),
    "SA.evolution": (
        "Which design choice could obstruct a deferred need? Explain the cost, escape route and trigger.",
        "Lựa chọn thiết kế nào có thể cản trở nhu cầu đã hoãn? Nêu chi phí, hướng thay đổi và thời điểm xem lại."),
}

MILESTONE_FIELDS = {
    "MVP": {
        "BA.experiment": (
            "State the riskiest value hypothesis, demo and signal that would change the next decision.",
            "Giả thuyết nào dễ sai nhất về giá trị? Demo gì và dấu hiệu nào sẽ làm thay đổi quyết định tiếp theo?"),
        "SA.limits": (
            "Choose the smallest safe design. What shortcut expires under what conditions?",
            "Chọn thiết kế tối thiểu an toàn. Giới hạn tạm thời nào phải xem lại và khi nào?"),
    },
    "UAT": {
        "BA.scenarios": (
            "Define business scenarios by role, sample data, expected results, acceptance owner and exit criteria.",
            "Nêu kịch bản theo vai trò, dữ liệu mẫu, kết quả mong đợi, người nghiệm thu và điều kiện kết thúc."),
        "SA.environment": (
            "Specify environment parity, data reset, integrations, substitutes and limits of the test.",
            "Nêu khác biệt môi trường, cách đặt lại dữ liệu, tích hợp thật hoặc mô phỏng và giới hạn kiểm thử."),
        "QC.acceptance": (
            "Record scenario runs, defects, retests and actual business sign-off state with evidence or pending owner.",
            "Ghi kết quả chạy kịch bản, lỗi, kiểm tra lại và bằng chứng nghiệm thu hoặc người đang chờ xác nhận."),
    },
    "PROD": {
        "BA.operations": (
            "Identify acceptance evidence, affected users, exceptional operations, support owner and stop criteria.",
            "Nêu bằng chứng nghiệm thu, nhóm chịu ảnh hưởng, ngoại lệ vận hành, đầu mối hỗ trợ và ngưỡng dừng."),
        "SA.resilience": (
            "Specify measurable service targets, privacy, capacity, data compatibility, monitoring and recovery drill.",
            "Nêu chỉ tiêu đo được, bảo vệ dữ liệu, tải, tương thích dữ liệu, giám sát và cách diễn tập khôi phục."),
        "QC.readiness": (
            "Record release checks, rollback rehearsal, alert verification, outstanding risks and go/no-go advice.",
            "Ghi kiểm tra phát hành, diễn tập hoàn tác, xác minh cảnh báo, rủi ro và đề xuất phát hành hay dừng."),
    },
}

TEMPLATES = {
    "en": ("\n# {title}\n\n## Outcome and scope\n\n"
           "TODO(agile): expected outcome, what is in scope and what is explicitly out of scope.\n\n"
           "## Acceptance criteria\n\n- [ ] TODO(agile): add verifiable criteria.\n\n"
           "## Decisions and limits\n\n"
           "Keep commands and outcomes in the validation header. Record only trade-offs and unfinished work here.\n"),
    "vi": ("\n# {title}\n\n## Kết quả và phạm vi\n\n"
           "TODO(agile): kết quả mong đợi, phạm vi làm và điều không làm.\n\n"
           "## Tiêu chí nghiệm thu\n\n- [ ] TODO(agile): ghi tiêu chí có thể kiểm chứng.\n\n"
           "## Quyết định và giới hạn\n\n"
           "Ghi lệnh và kết quả ở trường validation. Chỉ nêu đánh đổi và việc còn lại tại đây.\n"),
}

_language = ["en"]


def set_language(value):
    code = (value or "").replace("-", "_").split("_")[0].lower()
    if code in LANGUAGES:
        _language[0] = code


def t(message, /, **values):
    english, vietnamese = MESSAGES[message]
    text = vietnamese if _language[0] == "vi" else english
    return text.format(**values) if values else text


def require(condition, message):
    if not condition:
        raise ValueError(message)


def now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def read_text(path, errors="strict"):
    with open(path, encoding="utf-8", errors=errors) as stream:
        return stream.read()


def write_text(path, text, mode="w"):
    with open(path, mode, encoding="utf-8", newline="\n") as stream:
        stream.write(text)


def split0(text):
    return [item for item in text.split("\0") if item]


def literal(paths):
    """Pathspecs for plain paths: scope entries are never globs or pathspec magic."""
    return [":(literal)" + path for path in paths]


def git(root, *args, check=True):
    result = subprocess.run(["git", "-C", str(root), *args], text=True,
                            encoding="utf-8", errors="replace", stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            env=dict(os.environ, GIT_OPTIONAL_LOCKS="0"))
    if check and result.returncode:
        raise ValueError(result.stderr.strip() or t("git_failed", command=" ".join(args[:2])))
    if not check:
        return result
    # NUL-delimited lists may start with whitespace belonging to a tracked file.
    return result.stdout if "-z" in args else result.stdout.strip()


def worktrees(root):
    """Return Git's exact paths, branches, lock and administrative flags."""
    raw = git(root, "worktree", "list", "--porcelain", "-z")
    return [{field.partition(" ")[0]: field.partition(" ")[2] for field in entry.split("\0")}
            for entry in raw.rstrip("\0").split("\0\0") if entry]


def managed_path(root, relative):
    """Reject linked paths for managed records before opening or replacing files."""
    path = Path(root)
    parts = PurePosixPath(relative).parts
    require(parts and not PurePosixPath(relative).is_absolute() and ".." not in parts,
            t("unsafe_path", path=relative))
    for part in parts:
        path = path / part
        require(not path.is_symlink(), t("unsafe_path", path=relative))
    if path.exists():
        require(path.is_file() and path.stat().st_nlink == 1, t("unsafe_path", path=relative))
    return path


def ancestor(root, older, newer):
    return git(root, "merge-base", "--is-ancestor", older, newer, check=False).returncode == 0


def exists_at(root, ref, path):
    return git(root, "cat-file", "-e", ref + ":" + path, check=False).returncode == 0


def identifier(value):
    require(ID.fullmatch(value or ""), t("bad_id", value=value))
    return value


def scope_path(value):
    value = (value or "").rstrip("/")
    path = PurePosixPath(value)
    require(value.strip() and not path.is_absolute() and ".." not in path.parts and path.parts
            and not re.match(r"^[A-Za-z]:/", value) and "\0" not in value and "\r" not in value
            and path.parts[0] not in {".git", ".local"} and not any(c in value for c in "*?[]\\\n"),
            t("bad_scope", value=value))
    return path.as_posix()


def under(path, scope):
    return path == scope or path.startswith(scope + "/")


def normalize_shared_paths(paths, scopes):
    require(isinstance(paths, list) and all(isinstance(path, str) for path in paths),
            t("metadata_list", key="shared_paths"))
    shared = sorted({scope_path(path) for path in paths})
    for path in shared:
        require(path in scopes, t("shared_exact", path=path))
        require(not any(parent != path and under(path, parent) for parent in scopes),
                t("shared_directory", path=path))
    return shared


def declared_shared_paths(record):
    paths = record.get("shared_paths", [])
    require(paths == normalize_shared_paths(paths, record["scope"]), t("shared_invalid"))
    return paths


def strip_fences(text):
    return FENCE.sub("", text)


def check_credentials(text, path):
    for kind, pattern in CREDENTIALS:
        if pattern.search(text):
            raise ValueError(t("secret", kind=kind, path=path))


def highest_mode(*modes):
    require(all(mode in MODES for mode in modes), t("bad_mode"))
    return max(modes, key=MODES.index)


FAILED_RESULT = re.compile(
    r"\b(?:FAIL(?:ED|URE)?|SKIP(?:PED)?|NOT[ _-]*(?:RUN|PASS(?:ED)?|TESTED|VALIDATED)|PENDING|BLOCKED|ERROR)\b",
    re.I)
# A successful process can still report required tests as skipped (unittest, pytest, node:test).
INCOMPLETE_RUN = re.compile(
    r"(?im)^(?:\s*(?:SKIP(?:PED)?|NOT_RUN)\b|OK \(.*skipped=[1-9]|"
    r"[#ℹ] (?:skipped|cancelled|todo) [1-9]|.*\b[1-9]\d* skipped\b|Ran 0 tests?\b|[#ℹ] tests 0\b|"
    r".*\bPASS\s+(?:SKIP(?:PED)?|NOT[ _-]RUN)\b)")
FAILED_RUN = re.compile(r"(?im)^(?:\s*FAIL(?:ED)?\b|[#ℹ] fail [1-9]|.*\b[1-9]\d* failed\b|.*\bPASS\s+FAIL\b)")


def passing_validation(result):
    lines = [line for line in result.splitlines() if line.strip()]
    return (bool(lines) and PLACEHOLDER not in result and not FAILED_RESULT.search(result)
            and all(re.search(r"\bPASS\b", line) and re.search(r"[^\W_]", re.sub(r"\bPASS\b", "", line))
                    for line in lines))


def strict_evidence(metadata):
    missing = [key for key in STRICT_FIELDS if not metadata.get(key, "").strip()
               or PLACEHOLDER in metadata[key]]
    require(not missing, t("strict_evidence", fields=", ".join(missing)))
    require(passing_validation(metadata["validation"]), t("strict_result"))


def delivery_fields(milestone, business=True, discovery=True):
    fields = {**DELIVERY, **MILESTONE_FIELDS[milestone]}
    if business:
        fields.update(BUSINESS_FIELDS)
    if milestone == "MVP" and discovery:
        fields = {**DISCOVERY, **fields, **DISCOVERY_REVIEW}
    return fields


def delivery_body(milestone, language):
    """The same worksheet works before there is a checkout and in the assigned task."""
    index = int(language == "vi")
    criteria = (("Success with concrete inputs and outcome.", "Luồng đúng với dữ liệu và kết quả cụ thể."),
                ("Failure or boundary and recovery.", "Lỗi hoặc tình huống biên và cách xử lý."))
    observed = ("test and actual outcome", "phép thử và kết quả thực tế")[index]
    lines = []
    for role in ROLES:
        lines.append("## " + role + " · " + milestone)
        if role == "BA" and milestone == "MVP":
            lines.append(("Read references/continuity-211.md + references/product-210.md + references/evidence-29.md + references/interaction-28.md + references/review-27.md + references/decisions-26.md. Phase 1 · Run domain-discovery after BA.signals, before editing the proposal.",
                          "Đọc references/continuity-211.md + references/product-210.md + references/evidence-29.md + references/interaction-28.md + references/review-27.md + references/decisions-26.md. Bước 1 · Chạy domain-discovery sau BA.signals, trước khi viết đề xuất.")[index])
        for name, prompts in delivery_fields(milestone).items():
            if milestone == "MVP" and role == "BA" and name == "BA.problem":
                lines.append(("## BA · 2 · MVP proposal", "## BA · 2 · Đề xuất MVP")[index])
            if name.startswith(role + "."):
                if milestone == "MVP" and name == "BA.mock":
                    prompts = ("Sketch the primary interaction and a failure state.",
                               "Phác thao tác chính và trạng thái lỗi.")
                extra = quality_prompt(name, language) if milestone == "MVP" and name in QUALITY else ""
                lines.extend(["### " + name, PLACEHOLDER + ": " + prompts[index] + extra])
        if role == "BA":
            lines.extend(["### BA.criteria", "\n".join(
                f"- [ ] AC-{i} {PLACEHOLDER}: {prompt[index]}" for i, prompt in enumerate(criteria, 1))])
        if role == "QC":
            lines.extend(["### QC.results", "\n".join(
                f"- AC-{i} {PLACEHOLDER}: PASS/FAIL + {observed}" for i in (1, 2))])
    return "\n\n".join(lines) + "\n"


def delivery_sections(body):
    """Recognise visible level-three fields only. A second occurrence is ambiguous."""
    chunks = re.split(r"^(#{1,3} [^\n]*)$", strip_fences(body), flags=re.M)
    sections = {}
    for heading, value in zip(chunks[1::2], chunks[2::2]):
        if heading.startswith("### "):
            key = heading[4:].strip()
            sections[key] = value.strip() if key not in sections else ""
    return sections


def substantive(value):
    return (bool(re.search(r"[^\W_]", value)) and PLACEHOLDER not in value
            and not re.fullmatch(r"(?i)(?:\w|todo|tbd|n/?a|none|unknown|ok|pass|chưa rõ|không)[.!]?", value.strip()))


def check_business_links(sections, roles, ids):
    # Each challenge must test the promise it refers to. Other ACs may be cited too.
    links = {}
    sources = {"SA.start": "BA.start", "SA.cycle": "BA.cycle", "QC.business": "SA.counterexample"}
    for key in BUSINESS_FIELDS:
        if key.split(".")[0] not in roles or key == "BA.boundary":
            continue
        value = sections[key]
        refs = set(re.findall(r"\bAC-\d+\b", value))
        source = sources.get(key, "BA.criteria")
        related = links.get(source, ids)
        covers = related <= refs if key == "QC.business" else bool(related & refs)
        explanation = re.sub(r"\bAC-\d+\b", "", value).strip(" -,:.\n")
        require(refs <= ids and covers and substantive(explanation), t("br_trace", field=key, source=source))
        links[key] = refs


def proposal_digest(sections):
    """Preserve pre-existing backlog answers, while detecting early edits outside discovery."""
    entries = [(k, v) for k, v in sections.items()
               if k not in DISCOVERY and k.partition(".")[0] in ROLES]
    return hashlib.sha256(json.dumps(sorted(entries)).encode()).hexdigest()


def discovery_evidence(sections, include_sa=False):
    """Validate visible answers and reject headings, stock prompts and repeated text across fields."""
    def words(value):
        return " ".join(re.findall(r"[^\W_]+", value.casefold()))

    prompts = delivery_fields("MVP")
    seen = {words(prompt) for pair in prompts.values() for prompt in pair}
    seen.update(words(key) for key in prompts)
    required = {**DISCOVERY, **(DISCOVERY_REVIEW if include_sa else {})}
    if include_sa:
        seen.update(words(sections.get(key, "")) for key in prompts if key.startswith("BA.") and key not in DISCOVERY)
    missing = []
    for key in required:
        answer = re.sub(r"<!--.*?(?:-->|\Z)", "", sections.get(key, ""), flags=re.S)
        answer = re.sub(r"(?m)^\s*#{1,6}\s+.*$", "", answer).strip()
        normalized = words(answer)
        if (not substantive(answer) or normalized in seen
                or (key != "BA.brief" and len(normalized.split()) < 3)):
            missing.append(key)
        seen.add(normalized)
    require(not missing, t("delivery_fields", fields=", ".join(missing)))


# Only new MVP assignments use this evidence format. Keep earlier signed reviews readable.
QUALITY = {
    "BA.capabilities": (
        "[coverage] lifecycle and who resolves missing/conflicting inputs, [interruption] recovery, "
        "[inverse] similar data with a different meaning and reverse error.",
        "[coverage] vòng đời, ai xử lý thiếu/mâu thuẫn, [interruption] gián đoạn và phục hồi, "
        "[inverse] dữ liệu giống nhưng khác nghĩa và sai lầm chiều ngược."),
    "BA.signals": (
        "[cost] payer, frequency, current manual baseline, [value] benefit and break-even calculation, "
        "[switch] observation that would reverse the choice. Mark estimates.",
        "[cost] ai chịu công, tần suất, cách thủ công hiện tại, [value] lợi ích và cách tính hòa vốn, "
        "[switch] dấu hiệu đổi hướng. Đánh dấu ước tính."),
    "BA.rules": (
        "Mark the pivotal rule once with [rule] ID ASSUMED|INFERRED|UNKNOWN AC-n statement.",
        "Đánh dấu một quy tắc then chốt bằng [rule] ID ASSUMED|INFERRED|UNKNOWN AC-n nội dung."),
    "BA.boundary": (
        "[promise] ID AC-n observable scope for that rule, [limit] excluded claim, [revisit] when to reassess.",
        "[promise] ID AC-n cam kết quan sát được của quy tắc đó, [limit] điều loại trừ, [revisit] lúc xem lại."),
    "SA.challenge": (
        "[claim] assumption under test, [counter] concrete counterexample, [impact] cost of error, "
        "[test] cheaper test of same goal, [decision] reversal threshold, "
        "[alignment] ID AC-n MATCH evidence comparing rule, scope and interface. Return any conflict.",
        "[claim] giả định cần thử, [counter] phản ví dụ cụ thể, [impact] hệ quả sai, "
        "[test] cách rẻ hơn thử cùng mục tiêu, [decision] ngưỡng đảo quyết định, "
        "[alignment] ID AC-n MATCH đối chiếu quy tắc, phạm vi và giao diện. Trả lại nếu mâu thuẫn."),
    "SA.comparison": (
        "[shared] overlap, [ba] BA-only claim, [sa] SA-only claim, [gap] shared omission, [change] resulting decision.",
        "[shared] điểm chung, [ba] riêng BA, [sa] riêng SA, [gap] cả hai bỏ ngỏ, [change] quyết định sau đối chiếu."),
    "QC.review": (
        "[observed] ID AC-n MATCH actual user-visible observation against rule and limit. "
        "Return any conflict. With a sealed plan add [pretest] AC-n actual outcome for its negative case.",
        "[observed] ID AC-n MATCH kết quả người dùng thấy so với quy tắc và giới hạn. Trả lại nếu mâu thuẫn. "
        "Nếu có kế hoạch niêm phong thêm [pretest] AC-n kết quả tình huống âm đã dự kiến."),
}


# The rules here constrain declarations. Reviewers still decide whether the prose and the
# declared states accurately reflect the problem and what actually ran.
DECISIONS = {
    "BA.example": ("[scenario] CASE concrete input and outcome. Give each dataset its own ID.",
                   "[scenario] CASE dữ kiện và kết quả cụ thể. Mỗi bộ dữ liệu có mã riêng."),
    "BA.exception": ("[variant] OTHER distinct case, changed condition and reverse error.",
                     "[variant] OTHER mã ca khác, điều kiện đổi và sai lầm chiều ngược."),
    "BA.capabilities": ("[loss] indistinguishable states, excluded need and recovery or cost.",
                        "[loss] trạng thái dễ bị gộp, phần bỏ qua và cách phục hồi hoặc tổn thất."),
    "BA.signals": ("Use [switch] in five parts and incremental or qualitative [value] per evidence-29.md.",
                   "Dùng [switch] năm phần và [value] chênh lệch hoặc định tính theo evidence-29.md."),
    "BA.mock": ("[experience] AC-n WEB/UI/OTHER | user | distinctive test | shortcut risk. See product-210.md.",
                "[experience] AC-n WEB/UI/OTHER | người dùng | phép thử đặc trưng | rủi ro rút gọn. Xem product-210.md."),
    "SA.design": ("[walkthrough] AC-n | views | alternative | reversal per product-210.md.",
                  "[walkthrough] AC-n | các bước | phương án khác | điều kiện đổi theo product-210.md."),
    "BA.scope": ("[priority] rank importance, prerequisites and first experiment separately.",
                 "[priority] phân biệt việc quan trọng, phụ thuộc phải làm trước và thứ tự thử."),
    "BA.decisions": ("One to three [risk] ID LEVEL | assumption | grounds | impact | test | reversal | owner.",
                     "Một tới ba dòng [risk] ID LEVEL | giả định | căn cứ | hệ quả | phép thử | đảo hướng | người quyết định."),
    "BA.rules": ("Add [contract] RULE AC-n CASE JSON per decisions-26.md. Name the CASE on the AC line.",
                 "Thêm [contract] RULE AC-n CASE JSON theo decisions-26.md. Ghi mã CASE trên dòng AC tương ứng."),
    "SA.challenge": ("Begin [counter] with risk ID and [test] with the pivotal AC. Use [alignment] RULE AC-n MATCH CASE JSON only.",
                     "Mở đầu [counter] bằng mã rủi ro và [test] bằng AC trọng tâm. Chỉ ghi [alignment] RULE AC-n MATCH CASE JSON."),
    "DEV.changes": ("Add [demo] per product-210.md and [implemented] RULE AC-n MATCH CASE JSON with actual state.",
                    "Thêm [demo] theo product-210.md và [implemented] RULE AC-n MATCH CASE JSON theo kết quả thực thi."),
    "QC.review": ("Use [observed] RULE AC-n MATCH CASE JSON only. Add [experience] per product-210.md and [evidence] LEVEL basis and limitations.",
                  "Chỉ ghi [observed] RULE AC-n MATCH CASE JSON. Thêm [experience] theo product-210.md và [evidence] LEVEL căn cứ và giới hạn."),
}


def one_line(value, tag):
    value = re.sub(r"<!--.*?(?:-->|\Z)", "", strip_fences(value), flags=re.S)
    lines = re.findall(r"(?m)^[ \t]*(?:- )?\[" + tag + r"\][ \t]+(.+)$", value)
    require(len(lines) == 1, "Expected a single [" + tag + "]")
    return lines[0].strip()


def validate_exploration(sections, version=None):
    primary = tagged(sections, "BA.example", "scenario")["scenario"].split()[0]
    variant = tagged(sections, "BA.exception", "variant")["variant"].split()[0]
    require(identifier(primary) != identifier(variant), "Distinct discovery scenarios required")
    tagged(sections, "BA.capabilities", "loss")
    value = one_line(sections["BA.signals"], "value")
    formula = value.translate(str.maketrans({"×": "*", "−": "-", "≥": ">=", "≤": "<="}))
    if version in (29, 210, 211):
        choices = evidence_parts(sections, "BA.signals", "switch", 5)
        require(len(set(choices[0].casefold().split())) >= 3, "Give both observations for [switch]")
        if value.startswith("NOT_VALIDATED "):
            qualitative = evidence_parts(sections, "BA.signals", "value", 3)
            require(len(set(qualitative[0].split())) >= 4, "Give a qualitative baseline")
            return
        if "Δ" in formula:
            require("ΔM" in formula and "ΔC" in formula, "Use both increments")
            formula = formula.replace("ΔM", "M").replace("ΔC", "C")
    compact = re.sub(r"\s", "", formula)
    require(re.match(r"K\s*\*\s*\(\s*F\s*\*\s*d\s*-\s*M\s*\)\s*>=\s*C(?!\w|\s*[-+*/=<>])", formula)
            and "K*(F*d-M)<" not in compact,
            "BA.signals [value] use K*(F*d-M)>=C for break-even, define units and unknowns")


def assumptions(sections):
    risks = {}
    body = re.sub(r"<!--.*?(?:-->|\Z)", "", strip_fences(sections["BA.decisions"]), flags=re.S)
    for line in re.findall(r"(?m)^[ \t]*(?:- )?\[risk\][ \t]+(.+)$", body):
        parts = [s.strip() for s in line.split("|")]
        head = parts[0].split()
        require(len(head) == 2 and head[1] in ("LOCAL", "DESIGN", "VALUE", "STOP") and len(parts) == 7,
                "BA.decisions [risk] ID LEVEL | assumption | grounds | impact | test | reversal | owner")
        key = identifier(head[0])
        require(key not in risks and all(substantive(x) for x in parts[1:]) and
                len(set(parts[1:])) == 6, "Distinct risk and evidence required")
        risks[key] = head[1]
    require(1 <= len(risks) <= 3, "Identify one to three consequential [risk] assumptions")
    require("STOP" not in risks.values(), "STOP risk: resolve or remove the affected action before handoff")
    return risks


def unique_object(items):
    data = dict(items)
    require(len(data) == len(items), "Duplicate state key")
    return data


def state_map(raw):
    require(isinstance(raw, dict) and raw and all(ID.fullmatch(k) and (
        type(v) in (bool, int) or isinstance(v, str) and v.strip() or
        isinstance(v, list) and all(isinstance(x, str) and x.strip() for x in v))
        for k, v in raw.items()), "Use a nonempty state map with stable keys and literal values")
    return raw


def read_contract(sections):
    rule, _, ac, _, _ = pivotal_rule(sections)
    line = one_line(sections["BA.rules"], "contract").split(maxsplit=3)
    require(len(line) == 4 and line[:2] == [rule, ac], "BA.rules [contract] rule or AC mismatch")
    case = identifier(line[2])
    require(case in {one_line(sections[k], tag).split()[0] for k, tag in
                     (("BA.example", "scenario"), ("BA.exception", "variant"))}, "Unknown discovery CASE")
    criterion = next(row for row in sections["BA.criteria"].splitlines()
                     if re.match(r"^- \[[ xX]\] " + ac + " ", row))
    require(case in criterion.split(), "Name the contract CASE on its BA.criteria line")
    facts = json.loads(line[3], object_pairs_hook=unique_object)
    require(isinstance(facts, dict) and set(facts) == {"before", "after", "keep", "forbid"},
            "Expected before, after, keep and forbid in [contract]")
    before, after = (state_map(facts[k]) for k in ("before", "after"))
    keep, forbid = facts["keep"], state_map(facts["forbid"])
    require(before.keys() == after.keys() and isinstance(keep, list) and keep and
            all(isinstance(k, str) and k in before and digest(before[k]) == digest(after[k]) for k in keep),
            "Missing or changed preserved facts")
    require(all(k in after and digest(after[k]) != digest(v) for k, v in forbid.items()),
            "Forbidden outcome declared as success")
    return rule, ac, case, after


def evidence_parts(sections, field, tag, count):
    parts = [t.strip() for t in one_line(sections[field], tag).split("|")]
    normalized = [" ".join(re.findall(r"\w+", p.casefold())) for p in parts]
    require(len(parts) == count and len(set(normalized)) == count and
            all(len(set(p.split())) >= 3 for p in normalized[1:]),
            f"{field} [{tag}] requires {count} distinct parts with concrete evidence")
    return parts


def mutation(sections, raw):
    """One concrete incorrect result must differ in a named, checked fact."""
    _, _, _, expected = read_contract(sections)
    wrong = state_map(raw)
    require(wrong.keys() == expected.keys() and digest(wrong) != digest(expected)
            and all(type(wrong[k]) is type(expected[k]) for k in expected),
            "Mutation must cover the same facts and differ from the accepted result")
    return sorted(k for k in wrong if digest(wrong[k]) != digest(expected[k]))


def state_semantics(sections, original, failure, *alternatives):
    """Use a single canonical representation for sets. Sequence order remains observable."""
    rules = json.loads(one_line(sections["BA.rules"], "semantics"), object_pairs_hook=unique_object)
    require(isinstance(rules, dict) and set(rules) == {"sets", "ordered", "failure"},
            "Declare sets, ordered and failure in [semantics]")
    before = original["before"]
    arrays = {k for k, v in before.items() if isinstance(v, list)}
    names = []
    for key in ("sets", "ordered"):
        items = rules[key]
        require(isinstance(items, list) and all(isinstance(x, str) for x in items), "Expected key list")
        names.extend(items)
    require(len(names) == len(arrays) and set(names) == arrays, "Partition all list keys exactly once")
    for state in (before, original["after"], original["forbid"], failure, *alternatives):
        for key, value in state.items():
            require(key in before and type(value) is type(before[key]), "Inconsistent state types")
            if key in rules["sets"]:
                require(value == sorted(set(value)), "Use unique, sorted strings for a set")
    changed = sorted(k for k in before if digest(before[k]) != digest(failure[k]))
    allowed = rules["failure"]
    require((allowed == "unchanged" and not changed) or
            (isinstance(allowed, list) and bool(allowed) and all(isinstance(k, str) for k in allowed)
             and sorted(allowed) == changed), "Failure contradicts declared transition")


def approval_evidence(outcomes):
    claim = outcomes.get("approval", "")
    if claim.startswith("PASS "):
        parts = [p.strip() for p in claim[5:].split("|")]
        require(len(parts) == 3 and all(ID.fullmatch(p) and p.casefold() not in
                {"none", "unknown", "pending", "simulated", "model", "tbd"} for p in parts[:2])
                and parts[0].casefold() != parts[1].casefold() and substantive(parts[2])
                and len(set(parts[2].casefold().split())) >= 3,
                "Approval requires authority ID | decision reference ID | approved scope")


def probe_receipts(record, sections, lines):
    """Check paired test identifiers. The coordinator must still inspect the assertions."""
    _, ac, _, _ = read_contract(sections)
    sa = json.loads(one_line(sections["SA.challenge"], "wrong-state"), object_pairs_hook=unique_object)
    independent = record["second_opinion"]["evidence"]["wrongState"]
    roles = {"SA", "QC"} if digest(sa) != digest(independent) else {"SA", "QC", "EXTRA"}
    received = {}
    for line in lines:
        parts = line.split()
        require(len(parts) == 5 and parts[0:2] == ["AAW_PROBE", ac] and parts[2] in roles
                and ID.fullmatch(parts[3]) and parts[4] in ("CLEAN", "REJECT"), "Invalid probe receipt")
        _, _, role, test, outcome = parts
        check_credentials(test, "test")
        pair = received.setdefault(role, {"test": test, "results": []})
        require(pair["test"] == test and outcome not in pair["results"], "Duplicate or mismatched probe")
        pair["results"].append(outcome)
    require(set(received) == roles and len({x["test"].casefold() for x in received.values()}) == len(roles)
            and all(len(x["results"]) == 2 for x in received.values()),
            "Run CLEAN and REJECT controls for each distinct required probe: " + ", ".join(sorted(roles)))
    return {"ac": ac, "pairs": received, "design": record["second_opinion"]["token"]}


def journey_steps(sections, ac):
    """Compile the sealed use of an actual control into ordered, directed observations."""
    header = evidence_parts(sections, "SA.design", "journey", 4)[0].split()
    require(len(header) == 5 and header[0] == ac and header[1] in ("BOTH", "ONE", "RESULT")
            and header[2] in ("LIVE", "REOPEN") and all(ID.fullmatch(t) for t in header[3:])
            and header[3].casefold() != header[4].casefold(),
            "SA.design [journey] needs the experience AC, direction, persistence and distinct aliases")
    _, direction, lifetime, start, end = header
    for alias in (start, end):
        check_credentials(alias, "journey")
    steps = [("OPEN", start, end)]
    if lifetime == "REOPEN":
        steps.append(("RELOAD", end, end))
    if direction == "BOTH":
        steps.append(("BACK", end, start))
        if lifetime == "REOPEN":
            steps.append(("RESTORE", start, start))
    return [("AAW_VISIT", ac, *step) for step in steps]


def visit_receipt(sections, lines):
    """Only digests and the exercised steps enter the registry. Never execute worksheet text."""
    tag = evidence_parts(sections, "BA.mock", "experience", 4)[0].split()
    require(len(tag) == 2, "Missing experience AC")
    steps = journey_steps(sections, tag[0])
    require([tuple(line.split()) for line in lines] == steps,
            "AAW_VISIT must follow the sealed journey with the actual endpoints in order")
    return visit_summary(steps)


def visit_summary(steps):
    return {"ac": steps[0][1], "steps": [step[2] for step in steps], "sha256": digest(steps)}


def continuity_checks(record, sections, proof, ac):
    if record.get("quality_version") != 211:
        return
    require(evidence_parts(sections, "BA.mock", "distinction", 4)[0] == ac,
            "BA.mock [distinction] must test the experience AC")
    if "SA" in proof:
        steps = journey_steps(sections, ac)
        if "QC" in proof and panel(record):
            receipt = record.get("checks", {}).get("QC", {}).get("visits")
            require(receipt == visit_summary(steps),
                    "Missing or stale independent journey evidence")




def product_checks(record, sections, proof):
    """Trace the beneficiary task separately from the pivotal state transition."""
    if record.get("quality_version") not in (210, 211):
        return
    tag = evidence_parts(sections, "BA.mock", "experience", 4)[0].split()
    criteria = set(re.findall(r"(?m)^- \[[ xX]\] (AC-[1-9]\d*) ", sections["BA.criteria"]))
    require(len(tag) == 2 and tag[0] in criteria and tag[1] in ("WEB", "UI", "OTHER"),
            "BA.mock [experience] needs a current AC and WEB, UI or OTHER")
    ac, surface = tag
    continuity_checks(record, sections, proof, ac)
    if "SA" in proof:
        require(evidence_parts(sections, "SA.design", "walkthrough", 4)[0] == ac,
                "SA.design [walkthrough] must address the experience AC")
    if "DEV" in proof:
        anchor = evidence_parts(sections, "DEV.changes", "demo", 3)[0].split(maxsplit=1)
        require(len(anchor) == 2 and anchor[0] == ac and scope_path(anchor[1]) == anchor[1]
                and any(under(anchor[1], prefix) for prefix in record["scope"]),
                "DEV.changes [demo] must cite the experience AC and a file in scope")
    if "QC" in proof:
        require(evidence_parts(sections, "QC.review", "experience", 5)[0] == ac,
                "QC.review [experience] must report on the same AC")
        if surface == "WEB":
            evidence = one_line(sections["QC.review"], "evidence").split()
            browser = record.get("checks", {}).get("QC", {}).get("outcomes", {}).get("browser", "")
            require(evidence and evidence[0] in ("BROWSER", "USER") and browser.startswith("PASS "),
                    "WEB needs observed browser evidence and a passing browser outcome before close")


def require_demo(root, record, body, document):
    if record.get("quality_version") not in (210, 211):
        return
    entry = one_line(delivery_sections(body)["DEV.changes"], "demo").split("|", 1)[0].split(maxsplit=1)[1].strip()
    path = managed_path(root, entry)
    require(entry != document and path.is_file() and path.stat().st_size > 0 and
            entry in split0(git(root, "ls-files", "--cached", "--others", "--exclude-standard",
                                "-z", "--", ":(literal)" + entry)),
            "Demo must be a nonempty versionable file distinct from the worksheet")


def probe_observations(record, sections, probes, lines):
    """Compare emitted synthetic observations. Do not persist raw output."""
    _, ac, _, after = read_contract(sections)
    targets = {"SA": json.loads(one_line(sections["SA.challenge"], "wrong-state"), object_pairs_hook=unique_object),
               "QC": record["second_opinion"]["evidence"]["wrongState"]}
    observed = {}
    for line in lines:
        parts = line.split(maxsplit=5)
        require(len(parts) == 6 and parts[:2] == ["AAW_STATE", ac] and parts[2] in targets,
                "Invalid AAW_STATE observation")
        _, _, role, test, result, raw = parts
        require(probes["pairs"][role]["test"] == test and result in ("CLEAN", "REJECT")
                and result not in observed.setdefault(role, {}), "Duplicate or unbound observation")
        state = state_map(json.loads(raw, object_pairs_hook=unique_object))
        expected = after if result == "CLEAN" else targets[role]
        require(digest(state) == digest(expected), "Probe state disagrees with sealed " + role + " " + result)
        observed[role][result] = digest(state)
    require(len(lines) == 4, "Run AAW_STATE CLEAN and REJECT for both SA and QC")
    return observed


def interaction_checks(record, sections, proof):
    if record.get("quality_version") not in (28, 29, 210, 211):
        return
    _, ac, _, after = read_contract(sections)
    original = json.loads(one_line(sections["BA.rules"], "contract").split(maxsplit=3)[3])
    change = json.loads(one_line(sections["BA.rules"], "effects"), object_pairs_hook=unique_object)
    require(isinstance(change, dict) and set(change) == {"change", "preserve", "failure"},
            "BA.rules [effects] expects change, preserve and failure")
    before = original["before"]
    changed = {k for k in after if digest(before[k]) != digest(after[k])}
    for field, keys in (("change", changed), ("preserve", set(before) - changed)):
        items = change[field]
        require(isinstance(items, list) and all(isinstance(k, str) for k in items)
                and len(items) == len(keys) and set(items) == keys,
                "Partition all contract keys by actual effect: " + field)
    failure = state_map(change["failure"])
    require(failure.keys() == before.keys() and
            all(type(failure[k]) is type(before[k]) for k in before) and
            all(digest(failure[k]) == digest(before[k]) for k in original["keep"]),
            "Failure must cover all facts and preserve invariant keys")
    if record["quality_version"] in (29, 210, 211):
        state_semantics(sections, original, failure)
    resume = evidence_parts(sections, "BA.flow", "resume", 5)
    require(resume[0] in ac_ids(sections["BA.criteria"]), "Unknown AC in [resume]")
    dependencies = evidence_parts(sections, "BA.decisions", "depends", 4)
    chain = dependencies[0].split()
    risks = assumptions(sections)
    require(chain and set(chain) == set(risks) and len(chain) == len(risks),
            "BA.decisions [depends] must list each declared risk once")
    if "SA" not in proof:
        return
    combined = evidence_parts(sections, "SA.checks", "combine", 5)
    require(combined[0] in ac_ids(sections["BA.criteria"]), "Unknown AC in [combine]")
    probe = evidence_parts(sections, "SA.challenge", "mutation", 4)
    require(probe[0] == ac, "Mutation must name the pivotal AC")
    wrong = json.loads(one_line(sections["SA.challenge"], "wrong-state"), object_pairs_hook=unique_object)
    mutation(sections, wrong)
    if record["quality_version"] in (29, 210, 211):
        state_semantics(sections, original, failure, wrong)
        evidence_parts(sections, "SA.challenge", "decision", 3)
    if "QC" in proof:
        replay = evidence_parts(sections, "QC.review", "recheck", 5)
        require(replay[0] == ac, "Recheck both probes at the pivotal AC")


LESSONS = {
    "impact": "Compare every changed and preserved fact, including after failure.",
    "interaction": "Test rules jointly and separately, then vary the order.",
    "acceptance": "Try a plausible incorrect result against the actual acceptance test.",
    "interruption": "Compare similar histories that require different next actions.",
    "assumption": "Retest dependent decisions when a premise changes.",
    "handover": "Have a different person resume using only the durable evidence.",
    "cost": "Check the workload and stopping condition for each participant.",
    "other": "Review the return locally before generalizing.",
}


def review_summary(records):
    """Aggregate only known categories. Repeated returns are events, not unique defects."""
    counts = {}
    totals = {}
    for record in records:
        if record.get("quality_version") not in (28, 29, 210, 211):
            continue
        for e in record["events"]:
            role = e.get("from_role")
            if e["event"] == "handoff" and role and ROLES.index(role) < ROLES.index(e["to_role"]):
                totals[role] = totals.get(role, 0) + 1
            if ((e["event"] == "handoff" and role and ROLES.index(role) > ROLES.index(e["to_role"]))
                    or (e["event"] == "qc-review" and e["decision"] == "RETURN")):
                cause = e.get("cause", "other")
                if cause in LESSONS:
                    counts[cause] = counts.get(cause, 0) + 1
    return dict(forward=totals, returns=counts, checks={k: LESSONS[k] for k in counts})


def freeze_stage(record, body, role):
    if record.get("quality_version") in (28, 29, 210, 211):
        fields = reading(delivery_sections(body), role)["fields"]
        snapshots = record.setdefault("stage_seals", {})
        snapshots.setdefault(role, dict(at=now(), sha256=digest(fields), fields=fields))


def check_consequence(record, sections, proof):
    validate_exploration(sections, record.get("quality_version"))
    tagged(sections, "BA.scope", "priority")
    risks = assumptions(sections)
    rule, ac, case, expected = read_contract(sections)
    if "SA" in proof:
        challenge = tagged(sections, "SA.challenge", "counter test decision")
        high = {key for key, level in risks.items() if level == "VALUE"}
        require(challenge["counter"].split()[0] in (high or risks) and challenge["test"].split()[0] == ac,
                "SA.challenge must test a named critical risk and the pivotal AC")
    for role, field, key in (("SA", "SA.challenge", "alignment"), ("DEV", "DEV.changes", "implemented"),
                             ("QC", "QC.review", "observed")):
        if role not in proof:
            continue
        line = one_line(sections[field], key).split(maxsplit=4)
        require(len(line) == 5 and line[:4] == [rule, ac, "MATCH", case],
                field + " must cite the same rule, AC and CASE")
        actual = state_map(json.loads(line[4], object_pairs_hook=unique_object))
        require(digest(actual) == digest(expected), field + " contradicts the BA contract")
    if "QC" in proof:
        evidence = tagged(sections, "QC.review", "evidence")["evidence"].split()[0]
        require(evidence in ("MODEL", "SIMULATED", "BROWSER", "USER"), "Declare evidence level")
        outcomes = record.get("checks", {}).get("QC", {}).get("outcomes", {})
        if record.get("quality_version") in (29, 210, 211):
            approval_evidence(outcomes)
        if evidence in ("BROWSER", "USER"):
            require(outcomes.get("browser", "").startswith("PASS "), "Missing real browser evidence")
        if evidence == "USER":
            require(outcomes.get("usability", "").startswith("PASS "), "Missing user observation")
        if evidence in ("MODEL", "SIMULATED"):
            require(not any(outcomes.get(k, "").startswith("PASS ") for k in ("browser", "usability", "value")),
                    "Cannot upgrade simulated results")
        if outcomes.get("usability", "").startswith("PASS "):
            require(evidence == "USER", "Usability claims require USER observations")
        if outcomes.get("value", "").startswith("PASS "):
            require(evidence == "USER", "Value claims require USER observations")
            study = [v.strip() for v in one_line(sections["QC.review"], "study").split("|")]
            require(len(study) == 6 and all(ID.fullmatch(v) for v in study[:3])
                    and len({v.casefold() for v in study[:3]}) == 3
                    and all(substantive(v) for v in study[3:]) and len(set(study[3:])) == 3,
                    "Use distinct study participants and record baseline, result and limitations")
        return evidence


def reading(sections, role):
    # Bind free-text checks to what the reviewer actually saw, excluding the signature
    # itself and checkboxes that are ticked later. Never infer meaning from a digest.
    fields = {}
    for key, text in sections.items():
        if key.split(".")[0] in ROLES[:ROLES.index(role) + 1]:
            if key == ("SA.challenge" if role == "SA" else "QC.review"):
                text = re.sub(r"(?m)^[ \t]*(?:- )?\[audit\].*$", "", text).strip()
            fields[key] = re.sub(r"(?m)^- \[[xX]\] (AC-)", "- [ ] " + r"\1", text)
    return dict(token=digest([role, fields])[:16], fields=fields)


def require_reading(record, sections, role):
    if not (record.get("independent") and record.get("quality_version") in (26, 27, 28, 29, 210, 211)):
        return
    key = "SA.challenge" if role == "SA" else "QC.review"
    parts = [s.strip() for s in one_line(sections[key], "audit").split("|")]
    require(len(parts) == 4 and parts[0] == reading(sections, role)["token"] and
            len(set(parts[1:])) == 3 and all(len(set(x.casefold().split())) >= 4 for x in parts[1:]),
            "Repeat cross-check and record [audit] TOKEN | discrepancy | independent comparison | resolution")


for _key, _tags in {"BA.flow": "[resume]", "BA.decisions": "[depends]", "BA.rules": "[effects] [semantics]",
                    "SA.checks": "[combine]", "SA.challenge": "[mutation] [wrong-state]",
                    "QC.review": "[recheck]"}.items():
    extra = " " + _tags + " · interaction-28.md."
    DECISIONS[_key] = tuple(t + extra for t in DECISIONS.get(_key, ("", "")))


for _field, _tag in (("BA.mock", "[distinction]"), ("SA.design", "[journey]"), ("QC.review", "AAW_VISIT")):
    DECISIONS[_field] = tuple(t + " " + _tag + " · continuity-211.md." for t in DECISIONS[_field])


for _field, _extra in DECISIONS.items():
    QUALITY[_field] = tuple((old + " " + new).strip()
                            for old, new in zip(QUALITY.get(_field, ("", "")), _extra))


# Independent MVPs: the QC plan precedes disclosure of the design. The second
# opinion binds the complete candidate and the original first read, not only tags.
def panel(record):
    return record.get("quality_version") in (27, 28, 29, 210, 211) and bool(record.get("independent"))


def review_key(record, sections):
    return digest([record["independent"], record["qc_plan"]["sha256"], reading(sections, "SA")])


def decision_check(record, sections, data, first):
    require(isinstance(data, dict) and data.get("token") == review_key(record, sections),
            "Stale QC review. Export the current design again")
    level = data.get("severity")
    expected = {"CLEAR": "PASS", "DEFER": "PASS", "INVALID": "RETURN", "AUTHORITY": "BLOCK"}
    require(isinstance(level, str) and level in expected and data.get("verdict") == expected[level],
            "Invalid severity or verdict for QC review")
    require(type(data.get("consistent")) is bool and data.get("alternative") in ("REJECTED", "SURVIVES"),
            "State consistency and the outcome of the counterexample")
    if level == "DEFER":
        require(all(isinstance(data.get(k), str) and substantive(data[k]) for k in ("limit", "revisit"))
                and data["limit"] != data["revisit"], "Record a bounded exclusion and a condition to revisit it")
    ac = data.get("ac")
    require(isinstance(ac, str) and ac in ac_ids(sections["BA.criteria"]), "Invalid QC review criterion")
    fields = [data.get(k) for k in ("wrong", "distinguish", "finding", "resolution")]
    require(all(isinstance(v, str) and substantive(v) and len(set(v.casefold().split())) >= 4
                for v in fields) and len(set(fields)) == len(fields), "Independent QC reasoning required")
    require(isinstance(data.get("responsible"), str) and ID.fullmatch(data["responsible"]),
            "Name the decision owner")
    require(hashlib.sha256(first).hexdigest() == record["independent"]["SA"]["sha256"],
            "SA first read mismatch")
    if record.get("quality_version") in (28, 29, 210, 211):
        require(isinstance(data.get("cause"), str) and data["cause"] in LESSONS,
                "Name a general cause for the review")
        if data["verdict"] == "PASS":
            mutation(sections, data.get("wrongState"))
            if record["quality_version"] in (29, 210, 211):
                original = json.loads(one_line(sections["BA.rules"], "contract").split(maxsplit=3)[3])
                failure = json.loads(one_line(sections["BA.rules"], "effects"))["failure"]
                state_semantics(sections, original, failure, data["wrongState"])
            sa_probe = json.loads(one_line(sections["SA.challenge"], "wrong-state"), object_pairs_hook=unique_object)
            if digest(sa_probe) == digest(data["wrongState"]):
                require(isinstance(data.get("additionalProbe"), str) and substantive(data["additionalProbe"])
                        and len(set(data["additionalProbe"].casefold().split())) >= 4
                        and data["additionalProbe"] not in fields,
                        "Converging probes require a separate additionalProbe")
    if data["verdict"] == "PASS":
        statement = one_line(sections["SA.comparison"], "origin")
        require(len(statement.split()) >= 4 and statement in first.decode("utf-8"),
                "SA.comparison [origin] must quote the sealed first read")
        require(data.get("alternative") == "REJECTED" and data.get("consistent") is True,
                "Return a viable false success or contradictory design before approval")
    return data["verdict"]


def require_panel(record, sections):
    if panel(record):
        active = record.get("second_opinion", {})
        require(active.get("verdict") == "PASS" and active.get("token") == review_key(record, sections),
                "A fresh independent qc-review PASS is required before Dev")


def quality_prompt(key, language):
    index = int(language == "vi")
    return (" One line per tag. ", " Mỗi nhãn một dòng. ")[index] + QUALITY[key][index]


def tagged(sections, field, names):
    """One visible, distinct observation per tag. Semantics still require human review."""
    text = re.sub(r"<!--.*?(?:-->|\Z)", "", strip_fences(sections.get(field, "")), flags=re.S)
    result, seen = {}, set()
    for name in names.split():
        items = re.findall(r"(?m)^[ \t]*(?:- )?\[" + name + r"\][ \t]+(.+)$", text)
        error = f"{field} [{name}] requires one distinct evidence line"
        require(len(items) == 1, error)
        line = items[0].strip()
        normalized = " ".join(re.findall(r"[^\W_]+", re.sub(r"\bAC-\d+\b", "", line).casefold()))
        require(substantive(line) and len(set(normalized.split())) >= 4 and normalized not in seen, error)
        require(not re.search(r"\b(?:tôi đồng ý|i agree|looks good|đã thống nhất|nhất trí)\b", normalized)
                or len(normalized.split()) >= 12, error)
        seen.add(normalized)
        result[name] = line
    return result


def discovery_quality(sections):
    tagged(sections, "BA.capabilities", "coverage interruption inverse")
    tagged(sections, "BA.signals", "cost value switch")


def ac_ids(text):
    return set(re.findall(r"\bAC-\d+\b", text))


def pivotal_rule(sections):
    line = tagged(sections, "BA.rules", "rule")["rule"]
    fields = line.split(maxsplit=3)
    require(len(fields) == 4 and fields[1] in ("ASSUMED", "INFERRED", "UNKNOWN")
            and fields[2] in re.findall(r"(?m)^- \[[ xX]\] (AC-\d+) ", sections["BA.criteria"])
            and len(fields[3].split()) >= 4,
            "BA.rules [rule] ID ASSUMED|INFERRED|UNKNOWN AC-n statement")
    name, status, ac, statement = fields
    identifier(name)
    boundary = tagged(sections, "BA.boundary", "promise limit revisit")
    require(boundary["promise"].split()[:2] == [name, ac] and len(boundary["promise"].split()) >= 6,
            "BA.boundary must match BA.rules")
    return name, status, ac, statement, boundary["revisit"]


def quality_review(record, sections, proof):
    name, _, ac, _, _ = pivotal_rule(sections)
    if "SA" not in proof:
        return
    challenge = tagged(sections, "SA.challenge", "claim counter impact test decision alignment")
    if record.get("independent"):
        comparison = tagged(sections, "SA.comparison", "shared ba sa gap change")
        require(not set(challenge.values()).intersection(comparison.values()), "SA.comparison repeats challenge")
    for role, field, key in (("SA", "SA.challenge", "alignment"), ("QC", "QC.review", "observed")):
        if role in proof:
            value = tagged(sections, field, key)[key]
            visible = "\n".join(v for k, v in sections.items() if k.startswith(role + "."))
            require(value.split()[:3] == [name, ac, "MATCH"] and (record.get("quality_version") in (26, 27, 28, 29, 210, 211) or len(value.split()) >= 7)
                    and not re.search(r"\b(?:CONFLICT|MISMATCH|BLOCKER)\b", visible),
                    field + " rule, AC or surface conflict. Return for review")
    if record.get("independent"):
        plan = record.get("qc_plan", {})
        require(plan.get("ba") == proof["BA"], "Seal an independent qc-plan for the current BA handoff")
        if "QC" in proof:
            outcome = tagged(sections, "QC.review", "pretest")["pretest"]
            require(outcome.split()[0] == plan["negative"], "QC.review must report the preplanned negative case")


def knowledge_candidate(record, sections, existing):
    name, status, ac, statement, revisit = pivotal_rule(sections)
    entry = dict(statement=statement, status=status, revisit=revisit,
                 source=f'{record["id"]} BA.rules {ac} review {record["business_review"]["digest"]}')
    parse_knowledge(json.dumps({name: entry}))
    return dict(state="PENDING_REVIEW", action="REVIEW_EXISTING" if name in existing else "ADD",
                previous=digest(existing[name]) if name in existing else None, entries={name: entry})


def discovery_snapshot(metadata, sections):
    return {"title": metadata["title"], "fields": {key: sections.get(key, "") for key in DISCOVERY}}


def delivery_proof(metadata, body, through, business=True, discovery=False):
    """Check cumulative evidence. Pin reviewed text, allowing QC to tick the criteria later."""
    fields = delivery_fields(metadata["milestone"], business, discovery)
    sections = delivery_sections(body)
    roles = ROLES[:ROLES.index(through) + 1]
    if discovery:
        discovery_evidence(sections, "SA" in roles)
    required = [key for key in fields if key.partition(".")[0] in roles] + ["BA.criteria"]
    if through == "QC":
        required.append("QC.results")
    missing, seen = [], set()
    for key in required:
        value = sections.get(key, "")
        normalized = " ".join(value.casefold().split())
        if not substantive(value) or normalized in seen or value in fields.get(key, ()):
            missing.append(key)
        seen.add(normalized)
    require(not missing, t("delivery_fields", fields=", ".join(missing)))
    if "SA" in roles:
        require(not re.search(r"\bBLOCKER\b", strip_fences(body)), t("delivery_blocked"))

    ids, scenarios = set(), set()
    for line in sections["BA.criteria"].splitlines():
        if not line.strip():
            continue
        match = re.fullmatch(r"- \[([ xX])\] (AC-[1-9]\d*) +(.+)", line)
        require(match and match[2] not in ids and substantive(match[3]), t("delivery_ac"))
        require(through == "QC" or match[1] == " ", t("delivery_early"))
        scenario = " ".join(match[3].casefold().split())
        require(scenario not in scenarios, t("delivery_ac"))
        scenarios.add(scenario)
        ids.add(match[2])
    require(len(ids) >= 2, t("delivery_ac"))
    for role, key in (("SA", "SA.checks"), ("DEV", "DEV.changes")):
        if role in roles:
            refs = set(re.findall(r"\bAC-\d+\b", sections[key]))
            require(refs == ids, t("delivery_trace", field=key, ids=", ".join(sorted(ids))))
    if business:
        check_business_links(sections, roles, ids)
    if "DEV" in roles:
        require(passing_validation(metadata["validation"]), t("delivery_validation"))
    if through == "QC":
        results = set()
        for line in sections["QC.results"].splitlines():
            if not line.strip():
                continue
            match = re.fullmatch(r"- (AC-[1-9]\d*) PASS +(.+)", line)
            require(match and match[1] not in results and substantive(match[2])
                    and not FAILED_RESULT.search(match[2]), t("delivery_qc"))
            results.add(match[1])
        require(results == ids, t("delivery_trace", field="QC.results", ids=", ".join(sorted(ids))))

    sections["BA.criteria"] = re.sub(r"(?m)^- \[[xX]\]", "- [ ]", sections["BA.criteria"])
    proof = {}
    for role in roles:
        entries = [(k, sections[k]) for k in required if k.startswith(role + ".")]
        proof[role] = hashlib.sha256(json.dumps(sorted(entries)).encode()).hexdigest()
    return proof


def business_digest(metadata, proof):
    payload = [metadata["milestone"], metadata["title"], metadata["scope"], proof["BA"], proof["SA"]]
    return hashlib.sha256(json.dumps(payload).encode()).hexdigest()


def reviewed_delivery(record, metadata, body, through, deciding=False):
    business = "business_review" in record
    discovery = "domain_discovery" in record
    if discovery:
        history = record["domain_discovery"]
        require(history and history[-1]["snapshot"] == discovery_snapshot(metadata, delivery_sections(body)),
                t("dd_stale"))
    proof = delivery_proof(metadata, body, through, business, discovery)
    if "SA" in proof and record.get("challenge"):
        answers = require_answers(body, {key: CHALLENGE[key] for key in record["challenge"]})
        other = delivery_sections(body)
        for key, answer in answers.items():
            require(all(value != answer for field, value in other.items() if field != key),
                    t("delivery_fields", fields=key))
        proof["SA"] = digest([proof["SA"], answers])
    if discovery and record.get("quality_version") in (25, 26, 27, 28, 29, 210, 211):
        sections = delivery_sections(body)
        quality_review(record, sections, proof)
        if record["quality_version"] in (26, 27, 28, 29, 210, 211):
            check_consequence(record, sections, proof)
            interaction_checks(record, sections, proof)
            product_checks(record, sections, proof)
            for role in ("SA", "QC"):
                if role in proof:
                    require_reading(record, sections, role)
    for role in ROLES[:ROLES.index(record["role"])]:
        require(record["reviewed"].get(role) == proof[role], t("delivery_changed", role=role))
    if business and "SA" in proof and not deciding:
        require_panel(record, delivery_sections(body))
        review = record["business_review"]
        require(review["decision"] == "PASS" and review["digest"] == business_digest(metadata, proof),
                t("br_pass"))
    return proof


def parse_task(text):
    check_credentials(text, "task")
    text = text.replace("\r\n", "\n").lstrip("﻿")
    parts = text.split("---\n", 2)
    require(len(parts) == 3 and not parts[0], t("frontmatter_required"))
    metadata = {}
    # Split on "\n" only: JSON may legally hold U+2028, U+2029 or U+0085, which splitlines() would cut.
    for line in parts[1].split("\n"):
        if not line.strip():
            continue
        key, separator, value = line.partition(":")
        key = key.strip()
        require(separator and key and key not in metadata, t("frontmatter_line", line=line[:80]))
        try:
            metadata[key] = json.loads(value.strip())
        except ValueError:
            raise ValueError(t("frontmatter_json", key=key)) from None
    missing = [field for field in REQUIRED_FIELDS if field not in metadata]
    require(not missing, t("metadata_missing", fields=", ".join(missing)))
    for key in REQUIRED_FIELDS:
        if key not in ("scope", "depends_on"):
            require(isinstance(metadata[key], str), t("metadata_string", key=key))
    for key in ("scope", "depends_on"):
        require(isinstance(metadata[key], list) and all(isinstance(x, str) for x in metadata[key]),
                t("metadata_list", key=key))
    highest_mode(metadata.get("mode", "STANDARD"))
    if "milestone" in metadata:
        require(metadata["milestone"] in MILESTONES and metadata.get("role") in ROLES, t("delivery_bad"))
    for key in STRICT_FIELDS:
        require(isinstance(metadata.get(key, ""), str), t("metadata_string", key=key))
    # Scan decoded JSON too, so escaped characters cannot hide a credential in exported text.
    check_credentials(json.dumps(metadata, ensure_ascii=False), "task")
    identifier(metadata["id"])
    require(metadata["status"] in OPEN, t("status_open_only", statuses="/".join(OPEN)))
    require(metadata["title"].strip() and metadata["branch"] and metadata["target"], t("title_branch_target"))
    if metadata["owner"]:
        identifier(metadata["owner"])
    require(metadata["owner"] or metadata["status"] in ("backlog", "ready"), t("owner_required"))
    require(metadata["scope"], t("scope_required"))
    for item in metadata["scope"]:
        scope_path(item)
    declared_shared_paths(metadata)
    for item in metadata["depends_on"]:
        identifier(item)
    return metadata, parts[2]


def task_text(metadata, body):
    lines = "".join(key + ": " + json.dumps(value, ensure_ascii=False) + "\n" for key, value in metadata.items())
    return "---\n" + lines + "---\n" + body


def add_event(record, event, **fields):
    events = record.setdefault("events", [])
    events.append(dict({"at": now(), "event": event}, **fields))
    del events[:-MAX_EVENTS]


def public(record):
    output = dict(record)
    output.pop("events", None)
    output.pop("prepared_sheet", None)
    output.pop("stage_seals", None)
    output.pop("reviewed", None)
    output.pop("initial_proposal", None)
    if record.get("quality_version") in (29, 210, 211) and "second_opinion" in record:
        # Keep the independent probe private on routine handoffs and status.
        output["second_opinion"] = {k: v for k, v in record["second_opinion"].items()
                                    if k in {"owner", "token", "verdict", "at"}}
    if "domain_discovery" in record:
        output["domain_discovery"] = len(record["domain_discovery"])
    return output


def atomic_json(path, value):
    fd, temporary = tempfile.mkstemp(dir=str(path.parent), prefix="registry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(value, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, str(path))
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def lock_timeout():
    try:
        return max(0.0, float(os.environ.get("AGILE_LOCK_TIMEOUT", "30")))
    except ValueError:
        return 30.0


def try_lock(handle):
    try:
        if fcntl:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        else:  # pragma: no cover - native Windows
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        return True
    except BlockingIOError:
        return False
    except OSError:
        if fcntl:
            raise
        return False  # pragma: no cover - msvcrt reports contention as OSError


def unlock(handle):
    if fcntl:
        fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
    else:  # pragma: no cover - native Windows
        handle.seek(0)
        msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)


@contextmanager
def locked(path):
    timeout = lock_timeout()
    with open(path, "a+") as handle:
        deadline = time.monotonic() + timeout
        while not try_lock(handle):
            if time.monotonic() >= deadline:
                raise ValueError(t("lock_busy", seconds=int(timeout)))
            time.sleep(0.1)
        try:
            yield
        finally:
            unlock(handle)


def glob_regex(pattern):
    """Translate `**`, `*` and `?`; everything else, including brackets, is literal."""
    out, index = [], 0
    while index < len(pattern):
        if pattern.startswith("**/", index):
            out.append("(?:[^/]+/)*")
            index += 3
        elif pattern.startswith("**", index):
            out.append(".*")
            index += 2
        elif pattern[index] == "*":
            out.append("[^/]*")
            index += 1
        elif pattern[index] == "?":
            out.append("[^/]")
            index += 1
        else:
            out.append(re.escape(pattern[index]))
            index += 1
    return re.compile("".join(out) + r"\Z")


class PathPattern:
    """A literal path (matches itself and everything below it) or a glob with `*`, `**` and `?`."""

    def __init__(self, text, globbing, fail):
        value = text.strip() if isinstance(text, str) else ""
        if not value or value.startswith("/") or "\\" in value or ".." in PurePosixPath(value).parts:
            fail("invalid path pattern " + repr(text))
        self.text = value
        if globbing and value.endswith("/"):
            value += "**"
        self.regex = glob_regex(value) if globbing and ("*" in value or "?" in value) else None
        self.literal = None if self.regex else value.rstrip("/")

    def match(self, path):
        return bool(self.regex.match(path)) if self.regex else under(path, self.literal)


def string_list(value, name, fail):
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        fail(name + " must be a list of strings")
    return list(value)


def relative_dir(value, name, fail):
    path = PurePosixPath(value) if isinstance(value, str) and value.strip() else None
    if (path is None or path.is_absolute() or ".." in path.parts or "\\" in value or not path.parts
            or path.parts[0] in {".git", ".local"}):
        fail(name + " must be a relative directory inside the repository")
    return path.as_posix()


class Policy:
    SECTIONS = {
        "markdown": {"mode", "required", "allowed", "legacy", "forbidden_patterns"},
        "risk": {"standard_paths", "strict_paths"},
        "branches": {"kinds", "default_kind"},
        "integration": {"detect_squash"},
        "prune": {"disposable"},
    }

    def __init__(self, data, path):
        self.path = path

        def fail(problem):
            raise ValueError(t("policy_invalid", path=path, problem=problem))

        if not isinstance(data, dict):
            fail("expected a JSON object")
        self.version = data.get("version", 1)
        if self.version not in (1, 2):
            fail("unsupported version " + repr(self.version))
        self.language = data.get("language", "en")
        if self.language not in LANGUAGES:
            fail("language must be one of " + ", ".join(LANGUAGES))
        self.architecture = relative_dir(data.get("architecture_directory"), "architecture_directory", fail)
        self.tasks = relative_dir(data.get("task_directory"), "task_directory", fail)
        sections = {}
        for name, keys in self.SECTIONS.items():
            section = data.get(name, {})
            if not isinstance(section, dict):
                fail(name + " must be an object")
            unknown = sorted(set(section) - keys)
            if unknown:
                fail("unknown keys in " + name + ": " + ", ".join(unknown))
            sections[name] = section
        risk = sections["risk"]
        self.risk = {}
        for level, defaults in (("STRICT", STRICT_PATHS), ("STANDARD", STANDARD_PATHS)):
            key = level.lower() + "_paths"
            extra = string_list(risk.get(key, []), "risk." + key, fail)
            if len(extra) > 100 or any(len(item) > 256 or "\0" in item or re.match(r"^[A-Za-z]:", item.strip())
                                       for item in extra):
                fail("risk." + key + " needs up to 100 relative patterns of at most 256 characters")
            self.risk[level] = [PathPattern(item, True, fail) for item in (*defaults, *extra)]
        markdown = sections["markdown"]
        self.mode = markdown.get("mode", "enforce")
        if self.mode not in ("enforce", "warn", "off"):
            fail("markdown.mode must be enforce, warn or off")
        # Version 1 lists exact paths; version 2 sections accept globs.
        permanent = string_list(data.get("permanent_markdown", []), "permanent_markdown", fail)
        legacy = string_list(data.get("legacy_markdown", []), "legacy_markdown", fail)
        required = string_list(markdown.get("required", []), "markdown.required", fail)
        self.required = [PathPattern(item, False, fail).literal for item in permanent + required]
        self.allowed = ([PathPattern(item, False, fail) for item in permanent + required]
                        + [PathPattern(item, True, fail)
                           for item in string_list(markdown.get("allowed", []), "markdown.allowed", fail)])
        self.legacy = ([PathPattern(item, False, fail) for item in legacy]
                       + [PathPattern(item, True, fail)
                          for item in string_list(markdown.get("legacy", []), "markdown.legacy", fail)])
        patterns = string_list(markdown.get("forbidden_patterns", []), "markdown.forbidden_patterns", fail)
        if len(patterns) > 50 or any(len(item) > 500 for item in patterns):
            fail("markdown.forbidden_patterns allows at most 50 patterns of 500 characters")
        self.forbidden = []
        for item in patterns:
            try:
                self.forbidden.append(re.compile(item))
            except re.error as exc:
                fail("invalid regular expression " + repr(item) + ": " + str(exc))
        branches = sections["branches"]
        self.kinds = string_list(branches.get("kinds", list(DEFAULT_KINDS)), "branches.kinds", fail)
        if not self.kinds or not all(KIND.fullmatch(kind) for kind in self.kinds):
            fail("branches.kinds must be a non-empty list of lowercase names")
        self.default_kind = branches.get("default_kind", self.kinds[0])
        if self.default_kind not in self.kinds:
            fail("branches.default_kind must be one of branches.kinds")
        self.detect_squash = sections["integration"].get("detect_squash", False)
        if not isinstance(self.detect_squash, bool):
            fail("integration.detect_squash must be true or false")
        extra = string_list(sections["prune"].get("disposable", []), "prune.disposable", fail)
        if any("/" in item or not item.strip() for item in extra):
            fail("prune.disposable lists directory names, not paths")
        self.disposable = set(DEFAULT_DISPOSABLE) | set(extra)
        template = data.get("task_template", "")
        if not isinstance(template, str):
            fail("task_template must be a string")
        self.template = PathPattern(template, False, fail).literal if template.strip() else ""

    def path_mode(self, name):
        for level, patterns in self.risk.items():
            if any(pattern.match(name) or pattern.match(name + "/") for pattern in patterns):
                return level
        return "LIGHT"

    def allows(self, name):
        return any(pattern.match(name) for pattern in self.allowed)

    def is_legacy(self, name):
        return any(pattern.match(name) for pattern in self.legacy)


def load_policy(text, path):
    try:
        data = json.loads(text)
    except ValueError as exc:
        raise ValueError(t("policy_json", path=path, error=exc)) from None
    return Policy(data, path)


def policy_in(directory):
    for path in POLICY_PATHS:
        if (Path(directory) / path).is_file():
            return load_policy(read_text(managed_path(directory, path)), path)
    return None


def read_blobs(root, prefix, names):
    """Read many blobs from one snapshot through a single `git cat-file --batch` process."""
    if not names:
        return {}
    payload = "".join(prefix + name + "\n" for name in names).encode("utf-8")
    result = subprocess.run(["git", "-C", str(root), "cat-file", "--batch"], input=payload,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    require(result.returncode == 0, result.stderr.decode("utf-8", "replace").strip())
    output, position, blobs = result.stdout, 0, {}
    for name in names:
        end = output.index(b"\n", position)
        header = output[position:end].decode("utf-8", "replace")
        position = end + 1
        fields = header.split()
        require(len(fields) == 3 and fields[2].isdigit(), t("blob_missing", path=name))
        size = int(fields[2])
        blobs[name] = output[position:position + size].decode("utf-8", "replace")
        position += size + 1
    return blobs


# Routing describes the work, independently of the risk floor and staffing.
INTENTS = ("auto", "trivial", "fix", "change", "delta", "product")
OUTCOMES = {"browser": "NOT_RUN", "usability": "NOT_RUN",
            "value": "NOT_VALIDATED", "approval": "PENDING"}
RESULTS = ("PASS", "FAIL", "SKIP", "NOT_RUN")
TAGS = ("CONFIRMED", "INFERRED", "ASSUMED", "UNKNOWN")
CHALLENGE = {
    "SA.challenge": (
        "Challenge the product goal, a cheaper test of that goal, and evidence that would reverse the choice.",
        "Phản biện mục tiêu sản phẩm, cách thử cùng mục tiêu với chi phí thấp hơn và dấu hiệu khiến đổi hướng."),
    "SA.comparison": (
        "Compare sealed first reads. Record overlap, differences, gaps and what changed after disclosure.",
        "Đối chiếu hai bản độc lập. Ghi điểm chung, khác biệt, bỏ sót và điều thay đổi sau đối chiếu."),
}
DELTA = {
    "BA.delta": ("Cite current rules, sources and uncertainty. What changes and what stays true?",
                 "Dẫn quy tắc, nguồn và điều chưa rõ. Điều gì thay đổi và điều gì phải giữ nguyên?"),
    "SA.challenge": CHALLENGE["SA.challenge"],
    "DEV.regression": ("Show the changed case and a retained behavior with observed evidence.",
                       "Ghi bằng chứng cho tình huống mới và một hành vi cũ cần bảo toàn."),
}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


IMPACTS = ("limited", "unknown", "privacy", "money", "integrity", "irreversible", "access")


def consequences(args):
    """Structured operator assessment adds floors, never overrides a stronger signal."""
    if not args.assessment:
        return
    data = json.loads(read_text(Path(args.assessment)), object_pairs_hook=unique_object)
    fields = {"affected", "change", "repeat", "restore", "impacts"}
    require(isinstance(data, dict) and set(data) == fields and isinstance(data["impacts"], list)
            and data["impacts"] and all(isinstance(v, str) and v in IMPACTS for v in data["impacts"])
            and all(isinstance(data[k], str) and substantive(data[k]) for k in fields - {"impacts"}),
            "Expected affected, change, repeat, restore and impacts")
    check_credentials(json.dumps(data, ensure_ascii=False), "assessment")
    args.impact = sorted(set(args.impact + data["impacts"]))
    args.assessed = data


def classify(title, scopes, policy, intent="auto", mode=None, milestone=None, kind=None, impacts=()):
    """Consequences and policy set floors independently of the requested workflow."""
    words = " ".join(re.findall(r"[^\W_]+", unicodedata.normalize("NFC", title).casefold()))

    def matches(pattern):
        return re.search(r"\b(?:" + pattern + r")\b", words)

    if intent == "auto":
        digitize = re.match(r"(?:(?:tôi|chúng tôi|i|we) )?(?:muốn |cần |want to |need to )?"
                            r"(?:số hoá|số hóa|tin học hóa|digitize|digitalise|digitise)\b", words)
        if milestone or digitize or matches(
                                r"new product|greenfield|(?:build|create|need) (?:a |an )?(?:website|app|platform)|"
                                r"(?:muốn|cần) (?:một )?(?:hệ thống|phần mềm|trang web|ứng dụng)|"
                                r"(?:làm|xây dựng|tạo) (?:một )?(?:trang web|website|ứng dụng)"):
            intent = "product"
        elif matches(r"change (?:the )?rule|thay đổi quy tắc|đổi quy định"):
            intent = "delta"
        elif matches(r"typo|spelling|chính tả"):
            intent = "trivial"
        elif kind == "fix" or matches(r"fix|bug|sửa lỗi|hiển thị sai|khắc phục lỗi"):
            intent = "fix"
        else:
            intent = "change"
    require(not milestone or intent == "product", "Use --milestone only for a product increment")
    if intent == "product":
        milestone = milestone or "MVP"
    reasons = []
    # Companion tests do not on their own turn a local fix into an integration.
    implementation = [p for p in scopes if not re.search(
        r"(?:^|/)(?:tests?|__tests__)(?:/|$)|(?:^|/)test_[^/]+$|[._](?:test|spec)\.[^/]+$", p, re.I)]
    local = len(implementation or scopes) == 1
    impacts = sorted(set(impacts))
    require(set(impacts) <= set(IMPACTS), "Unknown impact")
    vague = matches(r"(?:unknown|uncertain|unclear|chưa rõ|không rõ|không chắc|chưa biết|occasionally|thỉnh thoảng)") or \
        re.fullmatch(r"(?:fix|fix (?:a |the )?bug|bug|sửa lỗi|sửa bug|bug fix|khắc phục lỗi)"
                     r"(?: nhỏ| nhanh| này| this| it| something)?", words)
    level = "LIGHT" if local and (intent in ("trivial", "fix") or
                                  mode == "LIGHT" and intent == "change") else "STANDARD"
    if not local:
        reasons.append("multiple implementation paths")
    if vague or "unknown" in impacts or matches(r"integration|tích hợp|nhiều thành phần|cross component"):
        level = highest_mode(level, "STANDARD")
        reasons.append("integration or uncertainty")
    # A single innocuous-looking path or a 'typo' label cannot cancel an observable consequence.
    copy_only = (intent == "trivial" and matches(r"typo|spelling|chính tả") and scopes and
                 all(re.search(r"\.(?:md|rst|txt)$", p, re.I) for p in scopes))
    # An explicit edit to a term in documentation may mention a sensitive concept.
    # Only ignore the noun, never an action, declared impact or a path floor.
    term_edit = copy_only and matches(r"chính tả (?:từ|chữ|cụm từ)|typo in (?:the )?(?:word|term)")
    for reason, pattern in (
        ("repeated durable effect", r"(?:xuất kho|nhập kho|ghi sổ|giữ chỗ|tạo đơn|trừ|thu phí|debit|deducted|stock)"
         r".{0,60}(?:hai (?:lần|lượt)|2 (?:lần|lượt)|lặp|trùng|twice|double)|"
         r"(?:ví|tài khoản|số dư).{0,24}(?:trừ|giảm|âm)|duplicate (?:stock|order|reservation)"),
        ("different principals", r"(?:xem|mở|tải|gửi|nhận|thấy|đọc|tìm|sửa).{0,75}"
         r"(?:người bên cạnh|chi nhánh khác|bộ phận khác|người lạ|khách kế tiếp|người khác)|"
         r"(?:chi nhánh|phòng ban|nhóm) a .{0,80}(?:chi nhánh|phòng ban|nhóm) b|"
         r"(?:lộ|gửi nhầm|hiện|xem được|in ra|lọt|đọc được).{0,70}(?:mật khẩu|thông tin riêng)|"
         r"(?:exposes?|leaks?|reveals?).{0,50}(?:password|private|other account)"),
        ("sensitive term", r"security|bảo mật|mật khẩu|password"),
        ("high consequence", r"data loss|mất dữ liệu|migration|di chuyển dữ liệu|authorization|"
         r"phân quyền|authentication|xác thực|public api|rollback|xóa nhầm|xoá nhầm|ghi đè|"
         r"permanent(?:ly)? delet(?:e|ed|ion)|corrupt(?:s|ed|ion)?|không thể khôi phục|vĩnh viễn"),
        ("transaction", r"ghi nợ|khấu trừ|tài khoản bị trừ|trừ tiền|thu tiền|trừ phí|tính phí|"
         r"bị (?:thanh toán|hoàn tiền)|(?:thanh toán|hoàn tiền).{0,30}(?:hai lần|2 lần|sai|nhầm)|"
         r"chuyển tiền|sai số dư|trừ hai lần|duplicate (?:payment|charge|debit)|debited twice"),
        ("money", r"thanh toán|hoàn tiền|payments?|billing"),
        ("charge error",
         r"double (?:charge|debit)|charged? twice|charged? (?:two|2) times|refunds?|payouts?|overcharged?"),
        ("disclosure", r"(?:xem|nhìn|thấy|đọc|mở|tải|sửa|truy cập|hiện|lộ|gửi).{0,90}"
         r"(?:đồng nghiệp|bảng lương|phiếu lương|hồ sơ lương)|"
         r"(?:view|see|read|access|show|export|expose)\w*.{0,80}(?:coworker|colleague|payroll|payslip)"),
        ("privacy or access", r"riêng tư|dữ liệu cá nhân|hồ sơ riêng|rò rỉ|trái phép|vượt quyền|lộ (?:dữ liệu|thông tin)|"
         r"(?:thấy|đọc|xem|sửa|tải|nhận|hiện|lấy|gửi|truy cập).{0,90}"
         r"(?:người|khách|tài khoản|đơn vị|nhóm|công ty|người dùng|khách hàng) khác|"
         r"(?:người|khách|user|tài khoản) a .{0,80}(?:người|khách|user|tài khoản) b|"
         r"(?:see|sees|view|read|edit|download|access|receives?|show|shows).{0,80}(?:another|other user|someone else|private)|"
         r"cross tenant|unauthorized|data leak|without permission|access control")):
        if matches(pattern) and not (copy_only and reason == "money" or term_edit and reason == "sensitive term"):
            reasons.append(reason)
            level = "STRICT"
    if milestone == "PROD" or set(impacts) - {"limited", "unknown"}:
        level = "STRICT"
        reasons.append("production" if milestone == "PROD" else "declared consequence")
    for path in scopes:
        if re.search(r"(?:^|[/._-])(?:payments?|billing|payouts?|refunds?|permissions?|acl|credentials?)(?:$|[/._-])",
                     path, re.I):
            level = "STRICT"
            reasons.append("sensitive path " + path)
        floor = policy.path_mode(path)
        level = highest_mode(level, floor)
        if floor != "LIGHT":
            reasons.append(path)
    level = highest_mode(level, mode or level)
    depth = {"product": "full", "delta": "delta"}.get(intent, "none")
    route = {"product": "DISCOVERY", "delta": "DELTA"}.get(intent, level)
    if intent == "trivial" and level == "LIGHT":
        route = "DIRECT"
    roles = (list(ROLES) if depth != "none" else
             ["SA", "DEV", "QC"] if level == "STRICT" else
             ["DEV", "QC"] if level == "STANDARD" else ["DEV"])
    return dict(intent=intent, route=route, mode=level, discovery=depth, roles=roles,
                milestone=milestone, reasons=reasons, impacts=impacts)


def knowledge(root, policy):
    path = managed_path(root, policy.architecture + "/domain.json")
    if not path.exists():
        return {}
    return parse_knowledge(read_text(path))


def parse_knowledge(raw):
    check_credentials(raw, "domain.json")
    entries = json.loads(raw)
    require(isinstance(entries, dict), "Expected a rule ID map in domain.json")
    check_credentials(json.dumps(entries, ensure_ascii=False), "domain.json")
    for name, entry in entries.items():
        identifier(name)
        require(isinstance(entry, dict) and entry.get("status") in TAGS
                and all(isinstance(entry.get(k), str) and substantive(entry[k])
                        for k in ("statement", "source", "revisit")), "Invalid domain rule " + name)
    return entries


def seal(role, owner, brief, filename):
    require(isinstance(brief, str) and isinstance(owner, str), "Invalid first read")
    identifier(owner)
    note = Path(filename).read_bytes()
    text = note.decode("utf-8")
    check_credentials(text + "\n" + brief, "first read")
    require(substantive(text) and substantive(brief), "Empty independent read")
    return dict(role=role, owner=owner, brief=brief, sha256=hashlib.sha256(note).hexdigest())


def receipts(args, milestone):
    if not (args.ba_note or args.sa_note):
        return {}
    require(milestone == "MVP" and args.ba_note and args.sa_note, "Both MVP receipts required")
    notes = {}
    for role, filename in (("BA", args.ba_note), ("SA", args.sa_note)):
        path = Path(filename)
        item = json.loads(read_text(path))
        require(isinstance(item, dict) and item == seal(role, item["owner"], item["brief"],
                                                       path.with_name("first.md")), "Invalid receipt " + role)
        notes[role] = item
    ba, sa = notes["BA"], notes["SA"]
    require(ba["brief"] == sa["brief"] and ba["owner"] == args.owner and
            ba["owner"] != sa["owner"] and ba["sha256"] != sa["sha256"], "Inconsistent first reads")
    return notes


def extra_fields(body, fields, language):
    existing = delivery_sections(body)
    for key, pair in fields.items():
        if key not in existing:
            body = body.rstrip() + "\n\n### " + key + "\n\n" + PLACEHOLDER + ": " + pair[language == "vi"] + "\n"
    return body


def require_answers(body, fields):
    sections = delivery_sections(body)
    answers = {}
    for name in fields:
        value = re.sub(r"<!--.*?(?:-->|\Z)", "", sections.get(name, ""), flags=re.S).strip()
        require(substantive(value) and value not in answers.values() and value not in fields[name],
                t("delivery_fields", fields=name))
        answers[name] = value
    return answers


def source_digest(root, document, ref=None):
    """Canonical Git content and modes. Exclude only the mutable task sheet.
    Do not stage anything or write local files into the Git object store."""
    entries = {}
    if ref:
        for row in split0(git(root, "ls-tree", "-r", "-z", ref)):
            info, name = row.split("\t", 1)
            mode, _, oid = info.split()
            entries[name] = [mode, oid]
    else:
        for row in split0(git(root, "ls-files", "--stage", "-z")):
            info, name = row.split("\t", 1)
            mode, oid, stage = info.split()
            require(stage == "0", "Resolve conflicts before verification")
            entries[name] = [mode, oid]
        dirty = set(split0(git(root, "diff", "--no-renames", "--name-only", "-z")))
        dirty.update(split0(git(root, "ls-files", "--others", "--exclude-standard", "-z")))
        for name in sorted(dirty - {document}):
            path = root / name
            if path.is_symlink():
                oid = subprocess.check_output(["git", "hash-object", "--stdin"], cwd=root,
                                              input=os.fsencode(os.readlink(path))).decode().strip()
                entries[name] = ["120000", oid]
            elif not path.exists():
                entries.pop(name, None)
            else:
                require(path.is_file(), "Resolve dirty submodule or special file: " + name)
                mode = "100755" if path.stat().st_mode & 0o100 else "100644"
                entries[name] = [mode, git(root, "hash-object", "--path=" + name, "--", name)]
    entries.pop(document, None)
    return digest(entries)


def require_verified(record, revision, metadata, role):
    proof = record.get("checks", {}).get(role)
    require(proof and proof["result"] == "PASS" and proof["source"] == revision
            and proof["validation"] == metadata["validation"] and proof["owner"] == record["owner"]
            and proof["scope"] == record["scope"], "Missing or stale verification. Run verify for " + role)
    if role == "QC" and record.get("developer_source"):
        require(revision == record["developer_source"], "Source changed after Dev checks. Return to DEV")


class Workflow:
    def __init__(self, directory, policy_required=True):
        self.root = Path(git(directory, "rev-parse", "--show-toplevel"))
        common = git(self.root, "rev-parse", "--git-common-dir")
        self.common = (self.root / common).resolve()
        # Git lists the main worktree first; every linked worktree path is stored relative to it.
        self.anchor = Path(worktrees(self.root)[0]["worktree"])
        self.state = self.common / "agent-workflow"
        self.policy = policy_in(self.root)
        require(self.policy or not policy_required, t("policy_missing", paths=" | ".join(POLICY_PATHS)))

    # Registry -----------------------------------------------------------------------------------------------

    @contextmanager
    def registry(self):
        require(not self.state.is_symlink(), t("unsafe_path", path=self.state))
        self.state.mkdir(exist_ok=True)
        with locked(managed_path(self.state, "registry.lock")):
            path = managed_path(self.state, "registry.json")
            data = json.loads(read_text(path)) if path.exists() else {"version": 1, "tasks": {}}
            require(isinstance(data, dict) and data.get("version") == 1 and isinstance(data.get("tasks"), dict),
                    t("registry_invalid", path=path))
            before = json.dumps(data, sort_keys=True)
            yield data
            if json.dumps(data, sort_keys=True) != before:
                atomic_json(path, data)

    def peek_tasks(self):
        """Unlocked read for planning a fetch; the locked read decides everything else."""
        try:
            return json.loads(read_text(self.state / "registry.json")).get("tasks", {})
        except (OSError, ValueError, AttributeError):
            return {}

    def document(self, task_id, policy=None):
        return (policy or self.policy).tasks + "/" + task_id + ".md"

    def policy_at(self, ref):
        for path in POLICY_PATHS:
            result = git(self.root, "show", ref + ":" + path, check=False)
            if result.returncode == 0:
                return load_policy(result.stdout, path)
        return None

    def owned(self, data, task_id, owner):
        record = data["tasks"].get(task_id)
        require(record, t("task_unknown", id=task_id))
        require(record["owner"] == owner, t("owner_mismatch"))
        require(record["status"] not in TERMINAL, t("task_terminal", id=task_id, status=record["status"]))
        worktree = (self.anchor / record["worktree"]).resolve()
        require(worktree == self.root.resolve(), t("wrong_worktree", path=worktree))
        require(git(self.root, "branch", "--show-current") == record["branch"],
                t("wrong_branch", branch=record["branch"]))
        return record

    def metadata_matches(self, record, metadata):
        for key in ("id", "owner", "branch", "target", "scope", "depends_on"):
            require(metadata[key] == record[key], t("metadata_differs", key=key))

        require(metadata.get("milestone") == record.get("milestone"), t("metadata_differs", key="milestone"))
        if "milestone" in record:
            require(metadata.get("role") == record["role"], t("metadata_differs", key="role"))
        require(declared_shared_paths(metadata) == declared_shared_paths(record),
                t("metadata_differs", key="shared_paths"))

    # Diffs ----------------------------------------------------------------------------------------------------

    def merge_base(self, first, second):
        result = git(self.root, "merge-base", first, second, check=False)
        return result.stdout.strip() if result.returncode == 0 else ""

    def effective_base(self, record, head="HEAD"):
        """The commit the task's own diff starts from, so merging or rebasing onto the target stays in scope.

        Before integration this is merge-base(HEAD, target). After a merge commit brought HEAD into the target,
        it is the merge-base with the target commit just before that merge. After a fast-forward the target's
        history is the task's own, so the last base seen before integration (`last_base`, saved by check,
        prepare-close and sync) is used. Anything else falls back to the recorded base.
        """
        base, target = record["base_oid"], record["target"]
        head = git(self.root, "rev-parse", head)
        candidate = ""
        if ancestor(self.root, head, target):
            chain = git(self.root, "rev-list", "--first-parent", target, "^" + base).split()
            low, high = 0, len(chain) - 1
            while low < high:  # Containing HEAD is monotonic along the first-parent chain.
                middle = (low + high + 1) // 2
                if ancestor(self.root, head, chain[middle]):
                    low = middle
                else:
                    high = middle - 1
            if chain and chain[low] != head:
                parent = git(self.root, "rev-parse", "--verify", "-q", chain[low] + "^1", check=False).stdout.strip()
                candidate = self.merge_base(head, parent) if parent else ""
            else:
                last = record.get("last_base", "")
                candidate = last if last and ancestor(self.root, last, head) else ""
        else:
            candidate = self.merge_base(head, target)
        if candidate and candidate != head and ancestor(self.root, base, candidate):
            return candidate
        return base

    def changed_paths(self, base):
        names = set(split0(git(self.root, "diff", "--no-renames", "--name-only", "-z", base)))
        names.update(split0(git(self.root, "ls-files", "--others", "--exclude-standard", "-z")))
        return names

    def task_paths(self, record, base, head):
        document = self.document(record["id"])
        return [name for name in split0(git(self.root, "diff", "--no-renames", "--name-only", "-z", base, head))
                if name != document]

    def remember_base(self, record, base, head="HEAD"):
        """Keep the latest pre-integration base: after a fast-forward it can no longer be derived."""
        if not ancestor(self.root, head, record["target"]):
            record["last_base"] = base

    def assessment(self, record, changed, policy):
        """The base policy and the current policy can independently raise the minimum."""
        original = self.policy_at(record["base_oid"])
        policies = [rule for rule in (original, policy) if rule]
        level = highest_mode(record.get("mode", "STANDARD"))
        if record.get("plan"):
            plan = classify(record["title"], sorted(set(changed) or set(record["scope"])), policy,
                            record["plan"]["intent"], level, record.get("milestone"),
                            impacts=record["plan"].get("impacts", []))
            level = plan["mode"]
        triggered = []
        for path in sorted(set(record["scope"]) | set(changed)):
            floor = highest_mode(*(rule.path_mode(path) for rule in policies))
            if floor != "LIGHT":
                triggered.append(path)
                level = highest_mode(level, floor)
        return level, triggered

    def check_architecture(self, decision, changed, policy, ref=None):
        if not decision.startswith("updated:"):
            return
        for name in changed:
            if not under(name, policy.architecture) or not (
                    name.lower().endswith(".md") or name == policy.architecture + "/domain.json"):
                continue
            if ref:
                entry = git(self.root, "--literal-pathspecs", "ls-tree", "-z", ref, "--", name)
                if entry.startswith(("100644 blob ", "100755 blob ")):
                    return
            elif managed_path(self.root, name).is_file():
                return
        raise ValueError(t("architecture_no_change", path=policy.architecture))

    def check_prepared(self, record, changed, policy, ref=None):
        if "prepared_mode" not in record:  # Existing reservations prepared by older helpers.
            return
        level, _ = self.assessment(record, changed, policy)
        require(highest_mode(level, record["prepared_mode"]) == record["prepared_mode"],
                t("late_risk", mode=level))
        if "prepared_source" in record:
            require(source_digest(self.root, self.document(record["id"], policy), ref) == record["prepared_source"],
                    "Stale verification after prepare-close. Restore the verified snapshot or reopen")
        self.check_architecture(record["architecture"], changed, policy, ref)

    def scope_check(self, record):
        # --no-renames: a rename also removes its old path, so both sides must belong to this task.
        base = self.effective_base(record)
        allowed = record["scope"] + [self.document(record["id"])]
        changed = self.changed_paths(base)
        outside = sorted(p for p in changed if not any(under(p, s) for s in allowed))
        shown = ", ".join(outside[:20]) + (" …" if len(outside) > 20 else "")
        require(not outside, t("outside_scope", paths=shown))
        self.remember_base(record, base)
        changed.discard(self.document(record["id"]))
        # Check throughout the first design review, including the interval between
        # plan, second opinion and handoff. Existing code is expected on rework.
        if panel(record) and record["role"] == "SA" and not any(
                e.get("to_role") == "DEV" for e in record["events"]):
            require(all(under(p, self.policy.architecture) and p.lower().endswith(".md") for p in changed),
                    "Wait for independent QC review and first Dev handoff before implementation")
        if record["status"] == "closing":
            self.check_prepared(record, changed, self.policy)
        return changed

    def content_matches(self, head, commit, paths):
        return bool(paths) and git(self.root, "diff", "--quiet", head, commit, "--", *literal(paths),
                                   check=False).returncode == 0

    def find_content_integration(self, record, head):
        """Find a target commit carrying exactly the task's file contents (squash, rebase or cherry-pick)."""
        base = self.effective_base(record, head)
        paths = self.task_paths(record, base, head)
        if not paths:
            return None
        document = self.document(record["id"])
        candidates = git(self.root, "rev-list", "--max-count=200", base + ".." + record["target"], "--",
                         *literal(paths))
        for commit in candidates.split():
            if self.content_matches(head, commit, paths) and not exists_at(self.root, commit, document):
                return commit
        return None

    # Markdown policy --------------------------------------------------------------------------------------------

    def documents(self, ref=None, staged=False):
        """Validate the Markdown policy of a snapshot; returns warnings, raises on enforced problems."""
        if ref:
            names = split0(git(self.root, "ls-tree", "-r", "--name-only", "-z", ref))
            prefix = ref + ":"
        elif staged:
            names = split0(git(self.root, "ls-files", "-z"))
            prefix = ":"
        else:
            names = [name for name in split0(git(self.root, "ls-files", "--cached", "--others",
                                                 "--exclude-standard", "-z")) if (self.root / name).is_file()]
            prefix = None
        present = set(names)

        def read(items):
            if prefix is None:  # Scanning only: undecodable bytes must not hide which file is checked.
                return {item: read_text(self.root / item, errors="replace") for item in items}
            return read_blobs(self.root, prefix, items)

        policy_path = next((path for path in POLICY_PATHS if path in present), None)
        require(policy_path, t("policy_missing_snapshot", paths=" | ".join(POLICY_PATHS)))
        policy = load_policy(read([policy_path])[policy_path], policy_path)
        overview = policy.architecture + "/overview.md"
        require(overview in present, t("overview_missing", path=overview))
        tasks, checked, problems, protected = [], [], [], set()
        if policy.mode != "off":
            problems.extend(t("required_missing", path=name) for name in policy.required if name not in present)
        for name in sorted(present):
            if not name.lower().endswith(".md") or any(under(name, folder) for folder in VENDORED_DIRS):
                continue
            task = under(name, policy.tasks)
            if task or under(name, policy.architecture):
                protected.add(name)
            if task:
                tasks.append(name)
            if policy.mode == "off":
                continue
            legacy = policy.is_legacy(name)
            if not (task or legacy or under(name, policy.architecture) or policy.allows(name)):
                problems.append(t("markdown_outside", path=name))
            elif not legacy and name not in tasks:
                checked.append(name)
        if prefix is None:
            for name in protected:
                managed_path(self.root, name)
        contents = read(sorted(protected | set(checked)))
        for name in sorted(protected):
            check_credentials(contents[name], name)
        branches, owners = {}, {}
        for name in tasks:
            try:
                metadata, _ = parse_task(contents[name])
            except ValueError as exc:
                raise ValueError(t("task_invalid", path=name, error=exc)) from None
            require(name == policy.tasks + "/" + metadata["id"] + ".md", t("task_filename", path=name))
            require(metadata["branch"] not in branches, t("shared_branch", path=name))
            branches[metadata["branch"]] = name
            if metadata["status"] in ("in_progress", "review"):
                require(metadata["owner"] not in owners, t("owner_many", path=name))
                owners[metadata["owner"]] = name
            if policy.mode != "off" and not policy.is_legacy(name):
                checked.append(name)
        for name in checked:
            content = contents[name]
            if PERSONAL_PATH.search(content):
                problems.append(t("personal_path", path=name))
            for pattern in policy.forbidden:
                if pattern.search(content):
                    problems.append(t("forbidden_content", path=name, pattern=pattern.pattern))
        if problems and policy.mode == "enforce":
            raise ValueError("\n".join(problems))
        return problems

    # Status ---------------------------------------------------------------------------------------------------

    def worktree_state(self, record, entries):
        """Only a missing path and matching Git evidence allow recovery."""
        path = Path(os.path.abspath(self.anchor / record["worktree"]))
        ref = "refs/heads/" + record["branch"]
        matches = [w for w in entries if w["worktree"] == str(path) or w.get("branch") == ref]
        exact = (len(matches) == 1 and matches[0]["worktree"] == str(path)
                 and matches[0].get("branch") == ref)
        require(path.resolve() == path, t("worktree_mismatch"))
        try:
            path.lstat()
        except FileNotFoundError:
            if not matches:
                return "missing"
            require(exact and "prunable" in matches[0] and "locked" not in matches[0],
                    t("worktree_mismatch"))
            return "prunable"
        require(exact and path.is_dir() and not path.is_symlink(), t("worktree_mismatch"))
        return "present"

    def release_stale(self, args, data):
        record = data["tasks"].get(args.id)
        require(record and record["id"] == args.id, t("task_unknown", id=args.id))
        require(record["owner"] == args.owner, t("owner_mismatch"))
        require(record["status"] in OPEN + ("closing",),
                t("task_terminal", id=args.id, status=record["status"]))
        require(args.reason.strip(), t("reason_required"))
        state = self.worktree_state(record, worktrees(self.root))
        require(state != "present", t("worktree_present"))
        released = dict(record, status="released", previous_status=record["status"],
                        release_reason=args.reason.strip(), released_at=now())
        if args.dry_run:
            return dict(public(released), dry_run=True)
        add_event(released, "release-stale", owner=args.owner, reason=args.reason.strip(), worktree_state=state)
        data["tasks"][args.id] = released
        return public(released)

    def status(self, data, show_all=False):
        result = {"version": __version__, "tasks": {}, "reviews": data.get("reviews", {}),
                  "unregistered_tasks": [], "problems": [], "hidden_terminal": 0}
        entries = worktrees(self.root)
        for task_id, record in sorted(data["tasks"].items()):
            if record["status"] in TERMINAL and not show_all:
                result["hidden_terminal"] += 1
                continue
            entry = json.loads(json.dumps(record if show_all else public(record)))
            if record["status"] not in TERMINAL:
                try:
                    state = self.worktree_state(record, entries)
                    if state != "present":
                        entry.update(problem=t("sync_missing_worktree", id=task_id),
                                     worktree_state=state, can_release=True)
                except (ValueError, OSError, RuntimeError) as exc:
                    entry.update(problem=str(exc), can_release=False)
            if record["status"] not in TERMINAL + ("closing",) and "problem" not in entry:
                worktree = self.anchor / record["worktree"]
                try:
                    policy = policy_in(worktree) or self.policy
                    path = worktree / self.document(task_id, policy) if policy else None
                    if path is None or not path.is_file():
                        entry.update(problem=t("document_missing", path=path), can_release=False)
                    else:
                        metadata, _ = parse_task(read_text(path))
                        self.metadata_matches(record, metadata)
                        entry["status"] = metadata["status"]
                except (ValueError, OSError, AttributeError) as exc:
                    entry["problem"] = str(exc)
            result["tasks"][task_id] = entry
        if self.policy:
            known = {key.casefold() for key in data["tasks"]}
            for path in sorted((self.root / self.policy.tasks).glob("*.md")):
                try:
                    metadata, _ = parse_task(read_text(path))
                except (ValueError, OSError) as exc:
                    result["problems"].append(path.name + ": " + str(exc))
                    continue
                if metadata["id"].casefold() not in known:
                    result["unregistered_tasks"].append(metadata)
        return result

    # Start and adopt ----------------------------------------------------------------------------------------------

    def require_shared_files(self, base_oid, paths):
        if not paths:
            return
        require(re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", base_oid), t("invalid_base"))
        entries = git(self.root, "--literal-pathspecs", "ls-tree", "-z", "--full-tree", base_oid, "--", *paths)
        regular_files = set()
        for entry in entries.split("\0")[:-1]:
            header, path = entry.split("\t", 1)
            mode, kind, _ = header.split()
            if kind == "blob" and mode in {"100644", "100755"}:
                regular_files.add(path)
        for path in paths:
            require(path in regular_files,
                    t("shared_file", path=path))

    def held_shared_files(self, record):
        try:
            paths = declared_shared_paths(record)
            if paths:
                self.require_shared_files(record["base_oid"], paths)
            return set(paths)
        except (ValueError, KeyError, TypeError, OSError):
            # An invalid declaration grants no exception to the existing scope lock.
            return set()

    def target_keys(self, target):
        """Recognize a local target and its upstream even before tracking is configured."""
        if target.startswith("refs/remotes/"):
            return {target}
        require(target.startswith("refs/heads/"), t("target_named"))
        name = target.removeprefix("refs/heads/")
        upstream = git(self.root, "for-each-ref", "--format=%(refname)%00%(upstream)", target)
        keys = {target, "refs/remotes/origin/" + name}
        for line in upstream.splitlines():
            ref, _, tracking = line.partition("\0")
            if ref == target and tracking:
                keys.add(tracking)
        return keys

    def check_reservations(self, records, owner, branch, target, scopes, shared_paths):
        targets = self.target_keys(target)
        for other in records:
            if other["status"] in TERMINAL:
                continue
            if other["status"] != "closing":  # A closing task has no active writer any more.
                require(other["owner"] != owner, t("owner_busy", owner=owner, id=other["id"]))
            require(other["branch"] != branch, t("branch_taken", branch=branch, id=other["id"]))
            pairs = [(a, b) for a in scopes for b in other["scope"] if under(a, b) or under(b, a)]
            if not pairs or targets.isdisjoint(self.target_keys(other["target"])):
                continue
            consent = shared_paths & self.held_shared_files(other) if shared_paths else set()
            conflicts = [f"{a} ↔ {b}" for a, b in pairs if a != b or a not in consent]
            require(not conflicts, t("scope_taken", id=other["id"], paths=", ".join(conflicts)))

    def remote_branch(self, branch):
        for remote in git(self.root, "remote").splitlines():
            ref = "refs/remotes/" + remote + "/" + branch
            if git(self.root, "show-ref", "--verify", "-q", ref, check=False).returncode == 0:
                return remote
        return ""

    def task_body(self, policy, ref, args, mode, delivery=False):
        text = ""
        if policy.template:
            if ref:
                result = git(self.root, "show", ref + ":" + policy.template, check=False)
                text = result.stdout if result.returncode == 0 else ""
            elif (self.root / policy.template).is_file():
                text = read_text(managed_path(self.root, policy.template))
        if delivery and not text:
            return "\n# " + args.title.strip() + "\n"
        if not text and mode == "LIGHT":
            return "\n# " + args.title.strip() + "\n\n- [ ] " + PLACEHOLDER + "\n"
        if not text and mode == "STRICT":
            prompt = ("Kiểm tra một trường hợp biên có thể bác bỏ cam kết quan trọng nhất. "
                      "Ghi kết quả thực tế và giới hạn của bằng chứng." if policy.language == "vi" else
                      "Test a boundary case that could disprove the most important claim. "
                      "Record the observed result and the limits of the evidence.")
            text = TEMPLATES[policy.language] + "\n" + PLACEHOLDER + ": " + prompt + "\n"
        text = text or TEMPLATES[policy.language]
        return text.replace("{title}", args.title.strip()).replace("{id}", args.id)

    def start(self, args, data):
        adopt = args.command == "adopt"
        identifier(args.id)
        identifier(args.owner)
        require(args.title.strip(), t("title_required"))
        scopes = sorted(set(scope_path(item) for item in args.scope))
        base_oid = git(self.root, "rev-parse", "--verify", args.base + "^{commit}")
        shared = normalize_shared_paths(args.shared_path, scopes)
        self.require_shared_files(base_oid, shared)
        target = git(self.root, "rev-parse", "--symbolic-full-name", args.target or args.base)
        require(target.startswith(("refs/heads/", "refs/remotes/")), t("target_named"))
        git(self.root, "rev-parse", "--verify", target + "^{commit}")
        for dependency in args.depends_on:
            identifier(dependency)
            previous = data["tasks"].get(dependency)
            require(previous and previous["status"] == "done", t("dependency_open", id=dependency))
            proof = previous["head"] if previous.get("integration", "ancestry") == "ancestry" \
                else previous["integrated_at"]
            require(ancestor(self.root, proof, base_oid), t("dependency_base", id=dependency))
        if adopt:
            policy = self.policy
            require(ancestor(self.root, base_oid, "HEAD"), t("adopt_base"))
            # A base newer than the fork point would hide the branch's earlier commits from the scope check.
            fork = self.merge_base("HEAD", target)
            require(fork and ancestor(self.root, base_oid, fork), t("adopt_fork", target=short(target)))
            branch = git(self.root, "branch", "--show-current")
            require(branch, t("detached"))
        else:
            # The new worktree is checked out from the base, so the base's policy governs it.
            policy = self.policy_at(base_oid)
            require(policy, t("base_policy"))
            kind = args.kind or policy.default_kind
            require(kind in policy.kinds, t("kind_invalid", kind=kind, kinds=", ".join(policy.kinds)))
            branch = kind + "/" + args.id
            require(git(self.root, "check-ref-format", "--branch", branch, check=False).returncode == 0,
                    t("branch_invalid", branch=branch))
        require(target != "refs/heads/" + branch, t("self_target"))
        require(args.id.casefold() not in {key.casefold() for key in data["tasks"]}, t("id_used", id=args.id))
        self.check_reservations(data["tasks"].values(), args.owner, branch, target, scopes, set(shared))
        destination = self.root if adopt else self.anchor / ".local" / "worktrees" / args.id
        relative = Path(os.path.relpath(str(destination), str(self.anchor))).as_posix()
        for record in data["tasks"].values():
            require(record["status"] in TERMINAL or record["worktree"] != relative, t("worktree_taken"))
        document = self.document(args.id, policy)
        metadata = {"id": args.id, "title": args.title.strip(), "owner": args.owner, "branch": branch,
                    "target": target, "status": "in_progress", "scope": scopes, "depends_on": args.depends_on,
                    "validation": "", "architecture": ""}
        if shared:
            metadata["shared_paths"] = shared
        path = managed_path(destination, document)
        inherited = None
        if adopt and path.exists():
            metadata, inherited = parse_task(read_text(path))
            require(declared_shared_paths(metadata) == shared, t("adopt_differs", key="shared_paths"))
            if metadata["status"] in ("backlog", "ready") and not metadata["owner"]:
                metadata.update(owner=args.owner, status="in_progress")
            for key, expected in (("id", args.id), ("owner", args.owner), ("branch", branch), ("target", target),
                                  ("scope", scopes), ("depends_on", args.depends_on)):
                require(metadata[key] == expected, t("adopt_differs", key=key))
        elif not adopt:
            require(not destination.exists() and not destination.is_symlink(), t("path_exists", path=relative))
            require(not (self.anchor / ".local").is_symlink() and not destination.parent.is_symlink(),
                    t("symlink_path"))
            require(git(self.anchor, "check-ignore", "-q", ".local/worktrees/" + args.id, check=False).returncode == 0,
                    t("ignore_needed", pattern=".local/worktrees/"))
            require(git(self.root, "show-ref", "--verify", "-q", "refs/heads/" + branch, check=False).returncode,
                    t("branch_exists", branch=branch))
            remote = self.remote_branch(branch)
            require(not remote, t("branch_remote", branch=branch, remote=remote))
            # A checkout with a linked parent could redirect the new record outside the repository.
            parents = [item.as_posix() for item in PurePosixPath(document).parents if item.parts]
            entries = git(self.root, "--literal-pathspecs", "ls-tree", "-z", base_oid, "--", *parents)
            for item in split0(entries):
                mode, name = item.split("\t", 1)
                if name in parents:
                    require(mode.startswith("040000 tree "), t("unsafe_path", path=name))
            # Claim a versioned backlog/ready task without discarding its acceptance criteria.
            existing = git(self.root, "show", base_oid + ":" + document, check=False)
            if existing.returncode == 0:
                previous, inherited = parse_task(existing.stdout)
                require(previous["status"] in ("backlog", "ready") and previous["owner"] in ("", args.owner),
                        t("base_task_busy"))
                for key in ("id", "branch", "target", "scope", "depends_on"):
                    require(previous[key] == metadata[key], t("base_task_differs", key=key))
                require(declared_shared_paths(previous) == shared, t("base_task_differs", key="shared_paths"))
                metadata = dict(previous, owner=args.owner, status="in_progress")
        plan = classify(metadata["title"], scopes, policy, args.intent, args.mode,
                        metadata.get("milestone", args.milestone), getattr(args, "kind", None), args.impact)
        notes = receipts(args, plan["milestone"])
        # Start from the chosen baseline even if main has unrelated local edits.
        if args.rule and not adopt:
            name = policy.architecture + "/domain.json"
            entry = git(self.root, "show", base_oid + ":" + name, check=False)
            rules = parse_knowledge(entry.stdout) if entry.returncode == 0 else {}
        else:
            rules = knowledge(self.root, policy) if args.rule else {}
        require(all(key in rules for key in args.rule), "Unknown domain rule. Run knowledge")
        declared = metadata.get("mode", plan["mode"])
        requested = highest_mode(declared, plan["mode"])
        milestone = plan["milestone"]
        if milestone:
            require(args.milestone in (None, milestone), t("metadata_differs", key="milestone"))
            requested = highest_mode(requested, "STRICT" if milestone == "PROD" else "STANDARD")
            # A new reservation has no verified handoffs, even if the record came from another clone.
            metadata.update(milestone=milestone, role="BA")
            if metadata["status"] == "review":
                metadata["status"] = "in_progress"
        inherited_paths = self.changed_paths(base_oid) if adopt else set()
        level, triggers = self.assessment(dict(metadata, mode=requested, base_oid=base_oid), inherited_paths, policy)
        metadata["mode"] = level
        if level == "STRICT":
            for key in STRICT_FIELDS:
                metadata.setdefault(key, "")
        body = inherited if inherited is not None else self.task_body(
            policy, None if adopt else base_oid, args, level, delivery=bool(milestone))
        if milestone:
            sections = delivery_sections(body)
            if "BA.problem" not in sections:
                body = body.rstrip() + "\n\n" + delivery_body(milestone, policy.language)
            else:
                # Upgrade an inherited worksheet without losing any of the original answers.
                additions = dict(BUSINESS_FIELDS)
                if milestone == "MVP":
                    additions.update(DISCOVERY)
                    additions.update(DISCOVERY_REVIEW)
                for key, prompts in additions.items():
                    if key not in sections:
                        prompt = prompts[int(policy.language == "vi")]
                        if milestone == "MVP" and key in QUALITY:
                            prompt += quality_prompt(key, policy.language)
                        body = body.rstrip() + f"\n\n### {key}\n\n{PLACEHOLDER}: {prompt}\n"
        challenge = list(CHALLENGE) if notes else ["SA.challenge"]
        if milestone:
            prompts = {key: tuple(value + (quality_prompt(key, lang) if milestone == "MVP" else "")
                                  for value, lang in zip(CHALLENGE[key], ("en", "vi"))) for key in challenge}
            body = extra_fields(body, prompts, policy.language)
        if plan["discovery"] == "delta":
            body = extra_fields(body, DELTA, policy.language)
        text = task_text(metadata, body)
        check_credentials(text, "task")
        if not adopt:
            git(self.root, "worktree", "add", "-b", branch, str(destination), base_oid)
            path = managed_path(destination, document)
        if inherited is not None:
            write_text(path, text)
        elif not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            write_text(path, text, mode="x")
        record = dict(metadata, worktree=relative, base=args.base, base_oid=base_oid, created_at=now())
        record["checks"] = {}
        record["plan"] = classify(metadata["title"], scopes, policy, plan["intent"], level, milestone, impacts=args.impact)
        record["required_outcomes"] = args.require_outcome
        if args.rule:
            record["rules"] = {key: digest(rules[key]) for key in args.rule}
        if getattr(args, "assessed", None):
            record["assessments"] = [args.assessed]
        if notes:
            record["independent"] = notes
        if milestone:
            record["challenge"] = challenge
            record["reviewed"] = {}
            record["business_review"] = {"decision": "PENDING"}
            if milestone == "MVP":
                record["quality_version"] = 211
                record["domain_discovery"] = []
                record["initial_proposal"] = proposal_digest(delivery_sections(body))
        add_event(record, args.command, owner=args.owner)
        data["tasks"][args.id] = record
        return dict(public(record), path=str(destination), document=document, risk_paths=triggers)

    # Scope, ownership and closing ----------------------------------------------------------------------------------

    def extend(self, args, data):
        """Add paths under the registry lock. Keep all existing reservations and sharing decisions."""
        record = self.owned(data, args.id, args.owner)
        require(record["status"] != "closing", t("already_closing", id=args.id))
        path = managed_path(self.root, self.document(args.id))
        metadata, body = parse_task(read_text(path))
        self.metadata_matches(record, metadata)
        require(args.scope or args.impact, "Supply a path or impact")
        prior = record.get("plan", {}).get("impacts", [])
        impacts = sorted(set(prior + args.impact))
        added = sorted({scope_path(item) for item in args.scope} - set(record["scope"]))
        scopes = sorted(record["scope"] + added)
        shared = normalize_shared_paths(declared_shared_paths(record), scopes)
        others = (other for key, other in data["tasks"].items() if key != args.id)
        self.check_reservations(others, args.owner, record["branch"], record["target"], scopes, set(shared))
        proposed = dict(record, scope=scopes)
        if impacts != prior:
            require(record.get("plan"), "Existing legacy reservation requires a manual risk review")
            proposed["plan"] = dict(record["plan"], impacts=impacts)
        changed = self.scope_check(proposed)
        level, triggers = self.assessment(proposed, changed, self.policy)
        level = highest_mode(level, metadata.get("mode", level))
        if added or impacts != prior:
            if impacts != prior:
                record["checks"] = {}
            metadata.update(scope=scopes, mode=level)
            if metadata["status"] == "review":
                metadata["status"] = "in_progress"
            if level == "STRICT":
                for key in STRICT_FIELDS:
                    metadata.setdefault(key, "")
            text = task_text(metadata, body)
            check_credentials(text, "task")
            write_text(path, text)
            record.update(scope=scopes, mode=level, status=metadata["status"])
            if record.get("plan"):
                record["plan"] = classify(metadata["title"], scopes, self.policy,
                                          record["plan"]["intent"], level, record.get("milestone"),
                                          impacts=impacts)
            if record.get("business_review", {}).get("decision") == "PASS":
                record["business_review"] = {"decision": "PENDING"}
            if getattr(args, "assessed", None):
                record.setdefault("assessments", []).append(args.assessed)
            add_event(record, "extend", owner=args.owner, added=added, mode=level, impacts=impacts)
        return dict(public(record), added=added, risk_paths=triggers, mode=level)

    def reopen(self, args, data):
        record = self.owned(data, args.id, args.owner)
        require(record["status"] == "closing" and record.get("prepared_sheet"), "No prepared task to reopen")
        path = managed_path(self.root, self.document(args.id))
        require(not path.exists(), "Task sheet already exists")
        metadata, body = parse_task(record["prepared_sheet"])
        self.metadata_matches(record, metadata)
        metadata.update(status="in_progress", validation="")
        if "milestone" in record:
            body = re.sub(r"(?m)^- \[[xX]\] (AC-\d+ )", r"- [ ] \1", body)
        path.parent.mkdir(parents=True, exist_ok=True)
        write_text(path, task_text(metadata, body), mode="x")
        for key in ("prepared_sheet", "prepared_at", "prepared_mode", "prepared_source", "outcomes", "knowledge_proposal"):
            record.pop(key, None)
        record.update(status="in_progress", validation="", checks={})
        add_event(record, "reopen", owner=args.owner)
        return public(record)

    def verify(self, args, data):
        record = self.owned(data, args.id, args.owner)
        role = record.get("role", "DEV")
        require(role in ("DEV", "QC") and record["status"] != "closing", "Verify from DEV or QC before closing")
        self.scope_check(record)
        document = self.document(args.id)
        path = managed_path(self.root, document)
        metadata, body = parse_task(read_text(path))
        self.metadata_matches(record, metadata)
        if args.result != "PASS" and not args.label:
            args.label = "Required verification"
        if args.label:
            require(substantive(args.label) and not FAILED_RESULT.search(args.label)
                    and len(args.label.splitlines()) == 1, "Use a concise test name")
            check_credentials(args.label, "label")
            metadata["validation"] = args.label + " " + args.result
        summary = metadata["validation"]
        if args.result == "PASS":
            require(passing_validation(summary), t("delivery_validation"))
        revision = source_digest(self.root, document)
        if role == "QC" and args.result == "PASS" and record.get("developer_source"):
            require(record["developer_source"] == revision, "Source changed after Dev checks. Return to DEV")
        outcomes = dict(OUTCOMES)
        claimed = set()
        for claim in args.outcome:
            key, _, value = claim.partition("=")
            state, _, evidence = value.partition(" ")
            require(key in outcomes and key not in claimed and state in RESULTS + (OUTCOMES[key],)
                    and substantive(evidence) and (state != "PASS" or not FAILED_RESULT.search(evidence)),
                    "Use --outcome 'dimension=STATUS evidence'")
            claimed.add(key)
            check_credentials(claim, "outcome")
            outcomes[key] = value
        proof = dict(result=args.result, source=revision, owner=args.owner, scope=list(record["scope"]),
                     validation=summary, at=now(), outcomes=outcomes,
                     method="command" if args.run else "attestation")
        if record.get("quality_version") in (29, 210, 211):
            approval_evidence(outcomes)
            if role == "QC" and panel(record) and args.result == "PASS":
                require(args.run, "Independent QC needs verify --run with paired controls")
                sections = delivery_sections(body)
                proof["probes"] = probe_receipts(record, sections, args.probes)
                if record["quality_version"] in (210, 211):
                    proof["observations"] = probe_observations(record, sections, proof["probes"], args.states)
                if record["quality_version"] == 211:
                    proof["visits"] = visit_receipt(sections, args.visits)
        if args.label:
            write_text(path, task_text(metadata, body))
        record.setdefault("checks", {})[role] = proof
        add_event(record, "verify", role=role, owner=args.owner, result=args.result, source=revision)
        return proof

    def domain_discovery(self, args, data):
        record = self.owned(data, args.id, args.owner)
        require("domain_discovery" in record and record["role"] == "BA" and record["status"] != "closing",
                t("dd_owner"))
        path = managed_path(self.root, self.document(args.id))
        metadata, body = parse_task(read_text(path))
        self.metadata_matches(record, metadata)
        require(metadata["status"] == "in_progress", t("dd_owner"))
        self.scope_check(record)
        sections = delivery_sections(body)
        discovery_evidence(sections)
        if record.get("quality_version") in (25, 26, 27, 28, 29, 210, 211):
            discovery_quality(sections)
            if record["quality_version"] in (26, 27, 28, 29, 210, 211):
                validate_exploration(sections, record.get("quality_version"))
        if record.get("independent"):
            require(record["owner"] == record["independent"]["BA"]["owner"], "Independent BA required")
            require(sections["BA.brief"] == record["independent"]["BA"]["brief"], "Brief differs from first read")
        history = record["domain_discovery"]
        if not history:
            require(proposal_digest(sections) == record["initial_proposal"], t("dd_first"))
        snapshot = discovery_snapshot(metadata, sections)
        if not history or history[-1]["snapshot"] != snapshot:
            history.append(dict(owner=args.owner, at=now(), snapshot=snapshot))
            add_event(record, "domain-discovery", owner=args.owner, revision=len(history))
        return public(record)

    def cross_check(self, args, data):
        record = self.owned(data, args.id, args.owner)
        role = record.get("role")
        require(record.get("quality_version") in (26, 27, 28, 29, 210, 211) and role in ("SA", "QC"), "Review as SA or QC")
        _, body = parse_task(read_text(managed_path(self.root, self.document(args.id))))
        return reading(delivery_sections(body), role)

    def qc_plan(self, args, data):
        record = self.owned(data, args.id, args.owner)
        require(record.get("quality_version") in (25, 26, 27, 28, 29, 210, 211) and record.get("independent")
                and record["role"] == "SA" and record["status"] == "in_progress",
                "Use qc-plan after independent BA handoff, before business-review")
        path = managed_path(self.root, self.document(args.id))
        metadata, body = parse_task(read_text(path))
        self.metadata_matches(record, metadata)
        proof = reviewed_delivery(record, metadata, body, "BA")
        sections = delivery_sections(body)
        if args.export:
            return {key: sections[key] for key in
                    ("BA.brief", "BA.scope", "BA.rules", "BA.boundary", "BA.criteria")}
        author = identifier(args.author)
        require(author not in {n["owner"] for n in record["independent"].values()},
                "QC must be distinct from BA and SA")
        prior = record.get("qc_plan")
        changes = self.scope_check(record)
        require(panel(record) or prior or not changes, "Seal initial QC plan before implementation")
        require(not prior or prior["ba"] != proof["BA"], "QC plan already sealed for this BA revision")
        require(not prior or prior["owner"] == author, "Keep the original QC author")
        raw = Path(args.file).read_bytes()
        text = raw.decode("utf-8")
        check_credentials(text, "qc-plan")
        cases = tagged({"plan": text}, "plan", "positive negative oracle")
        for key in ("positive", "negative"):
            refs = ac_ids(cases[key])
            require(refs == {cases[key].split()[0]} and refs <= set(re.findall(
                r"(?m)^- \[ \] (AC-\d+) ", sections["BA.criteria"])),
                    "Cite one current AC in each QC case")
        plan = dict(owner=author, ba=proof["BA"], at=now(), sha256=hashlib.sha256(raw).hexdigest(),
                    negative=next(iter(ac_ids(cases["negative"]))), revision=1 if not prior else prior["revision"] + 1)
        record["qc_plan"] = plan
        add_event(record, "qc-plan", owner=author, sha256=plan["sha256"], ba=proof["BA"])
        return plan

    def qc_review(self, args, data):
        record = self.owned(data, args.id, args.owner)
        require(panel(record) and record["role"] == "SA" and record["status"] == "in_progress"
                and record.get("qc_plan") and record["business_review"]["decision"] != "PASS",
                "Use qc-review after qc-plan and before business-review PASS")
        plan = record["qc_plan"]
        require(args.author == plan["owner"] and args.owner == record["independent"]["SA"]["owner"],
                "Keep the original QC and SA owners")
        self.scope_check(record)
        metadata, body = parse_task(read_text(managed_path(self.root, self.document(args.id))))
        self.metadata_matches(record, metadata)
        reviewed_delivery(record, metadata, body, "SA", deciding=True)
        sections = delivery_sections(body)
        freeze_stage(record, body, "SA")
        token = review_key(record, sections)
        first = Path(args.first).read_bytes()
        require(hashlib.sha256(first).hexdigest() == record["independent"]["SA"]["sha256"],
                "SA first read mismatch")
        if args.export:
            return dict(token=token, first=first.decode("utf-8"), fields=reading(sections, "SA")["fields"])
        raw = read_text(Path(args.file))
        check_credentials(raw, "qc-review")
        result = json.loads(raw, object_pairs_hook=unique_object)
        decision = decision_check(record, sections, result, first)
        prior = record.get("second_opinion", {})
        require(prior.get("token") != token, "Revise the rejected evidence before requesting a new verdict")
        record["second_opinion"] = dict(owner=args.author, token=token, verdict=decision,
                                        evidence=result, at=now())
        add_event(record, "qc-review", owner=args.author, decision=decision, token=token,
                  evidence=digest(result), severity=result["severity"], responsible=result["responsible"],
                  cause=result.get("cause", "other"))
        return record["second_opinion"]

    def business_review(self, args, data):
        record = self.owned(data, args.id, args.owner)
        require(record.get("milestone") and record.get("role") == "SA" and "business_review" in record
                and record["status"] != "closing", t("br_owner"))
        reason = args.reason.strip()
        require(substantive(reason) and len(reason.splitlines()) == 1
                and (args.to_owner is not None) == (args.decision == "RETURN"), t("br_args"))
        check_credentials(reason, "business-review")
        path = managed_path(self.root, self.document(args.id))
        metadata, body = parse_task(read_text(path))
        self.metadata_matches(record, metadata)
        review = dict(decision=args.decision, owner=args.owner, reason=reason, at=now())
        if record.get("independent"):
            require(args.owner == record["independent"]["SA"]["owner"], "Independent SA required")
        if args.decision == "PASS":
            freeze_stage(record, body, "SA")
            require(metadata["status"] == "in_progress", t("delivery_step"))
            require(not FAILED_RESULT.search(reason) and not re.search(r"\bBLOCKER\b", reason), t("br_args"))
            self.scope_check(record)
            proof = reviewed_delivery(record, metadata, body, "SA", deciding=True)
            if record.get("quality_version") in (25, 26, 27, 28, 29, 210, 211):
                require(len(set(re.findall(r"\w+", reason.casefold()))) >= 6,
                        "Explain the business-review decision with concrete evidence")
            require_panel(record, delivery_sections(body))
            review["digest"] = business_digest(metadata, proof)
        elif args.decision == "BLOCK":
            metadata["status"] = record["status"] = "blocked"
            write_text(path, task_text(metadata, body))
        record["business_review"] = review
        add_event(record, "business-review", decision=args.decision, owner=args.owner, reason=reason)
        if args.decision == "RETURN":
            transfer = argparse.Namespace(id=args.id, from_owner=args.owner, to_owner=args.to_owner,
                                          to_role="BA", reason=reason, cause=args.cause)
            return self.handoff(transfer, data)
        return public(record)

    def handoff(self, args, data):
        record = self.owned(data, args.id, args.from_owner)
        require(record["status"] != "closing", t("handoff_closing"))
        identifier(args.to_owner)
        for other in data["tasks"].values():
            if other["id"] != args.id and other["status"] not in TERMINAL + ("closing",):
                require(other["owner"] != args.to_owner, t("owner_busy", owner=args.to_owner, id=other["id"]))
        path = managed_path(self.root, self.document(args.id))
        metadata, body = parse_task(read_text(path))
        self.metadata_matches(record, metadata)
        details = {}
        if record.get("qc_plan"):
            target = args.to_role or record["role"]
            qc = record["qc_plan"]["owner"]
            require((target == "QC") == (args.to_owner == qc), "Respect the sealed QC assignment")
            if target == "DEV":
                require(args.to_owner not in {n["owner"] for n in record["independent"].values()},
                        "Use a distinct developer")
        if args.to_role:
            current = record.get("role")
            require(record.get("milestone") and current in ROLES, t("delivery_step"))
            step = ROLES.index(args.to_role) - ROLES.index(current)
            require(step == 1 or step < 0, t("delivery_step"))
            if record.get("independent"):
                for role, owner in ((current, args.from_owner), (args.to_role, args.to_owner)):
                    if role in record["independent"]:
                        require(record["independent"][role]["owner"] == owner, "First read owner mismatch")
            details.update(from_role=current, to_role=args.to_role)
            if step < 0:
                require(args.reason and args.reason.strip(), t("delivery_step"))
                check_credentials(args.reason, "handoff")
                details["reason"] = args.reason.strip()
                details["cause"] = args.cause
                # Preserve the notes for diagnosis. Require new verification before another QC pass.
                record["checks"] = {}
                record.pop("developer_source", None)
                metadata["validation"] = ""
                if args.to_role in ("BA", "SA") and "business_review" in record:
                    record["business_review"] = {"decision": "PENDING"}
                for role in ROLES[ROLES.index(args.to_role):]:
                    record["reviewed"].pop(role, None)
            else:
                require(not args.reason and metadata["status"] == "in_progress", t("delivery_step"))
                self.scope_check(record)
                record["reviewed"] = reviewed_delivery(record, metadata, body, current)
                if current == "BA":
                    freeze_stage(record, body, current)
                if current == "DEV":
                    require_demo(self.root, record, body, self.document(args.id))
                    revision = source_digest(self.root, self.document(args.id))
                    require_verified(record, revision, metadata, "DEV")
                    record["developer_source"] = revision
            metadata.update(role=args.to_role, status="in_progress")
            record.update(role=args.to_role, status="in_progress")
        else:
            require(not args.reason, t("delivery_step"))
        if not args.to_role and record.get("role") in record.get("independent", {}):
            require(args.to_owner == record["owner"], "First read owner mismatch")
        if (not args.to_role and record.get("role") == "SA" and args.to_owner != record["owner"]
                and "business_review" in record):
            record["business_review"] = {"decision": "PENDING"}
        metadata["owner"] = args.to_owner
        write_text(path, task_text(metadata, body))
        record["owner"] = args.to_owner
        add_event(record, "handoff", owner=args.from_owner, to=args.to_owner, **details)
        return public(record)

    def pr_description(self, record, metadata, body, level):
        lines = body.strip().splitlines()
        if lines and lines[0].strip() == "# " + metadata["title"].strip():
            lines = lines[1:]
        section = "\n\n" + t("mode_info", mode=level)
        if "milestone" in record:
            section += "\n\n" + t("delivery_status", milestone=record["milestone"], role=record["role"])
            if "business_review" in record:
                decision = record["business_review"]
                section += "\n\n## Business Review\n\n" + " · ".join(
                    decision[key] for key in ("decision", "owner", "at", "reason"))
        if level == "STRICT":
            for key in STRICT_FIELDS:
                section += "\n\n## " + t("pr_" + key) + "\n\n" + metadata[key].strip()
        section += "\n\n## Evidence\n\n" + record["prepared_source"]
        for key, value in record["outcomes"].items():
            section += f"\n- {key} · {value}"
        target = record["target"].replace("refs/heads/", "").replace("refs/remotes/", "")
        return ("# " + metadata["title"].strip() + "\n\n" + "\n".join(lines).strip() + "\n\n## "
                + t("pr_validation") + "\n\n" + metadata["validation"].strip() + "\n\n## " + t("pr_architecture")
                + "\n\n" + metadata["architecture"].strip() + section + "\n\n---\n"
                + t("pr_footer", id=record["id"], branch=record["branch"], target=target) + "\n")

    def save_pr_description(self, task_id, text):
        """Keep the PR/MR text as ignored local evidence in the main checkout; return its path or None."""
        relative = ".local/agent-runs/" + task_id + "/pr-description.md"
        if git(self.anchor, "check-ignore", "-q", relative, check=False).returncode or \
                (self.anchor / ".local").is_symlink():
            return None
        try:
            path = managed_path(self.anchor, relative)
            path.parent.mkdir(parents=True, exist_ok=True)
            write_text(path, text, mode="x")
        except (ValueError, OSError):
            return None  # The caller returns the text instead; the record is still intact at this point.
        return str(path)

    def prepare_close(self, args, data):
        record = self.owned(data, args.id, args.owner)
        require(record["status"] != "closing", t("already_closing", id=args.id))
        changed = self.scope_check(record)
        warnings = self.documents()
        path = managed_path(self.root, self.document(args.id))
        require(path.is_file(), t("document_missing", path=self.document(args.id)))
        metadata, body = parse_task(read_text(path))
        self.metadata_matches(record, metadata)
        require(metadata["status"] == "review", t("needs_review"))
        if "milestone" in record:
            require(record["role"] == "QC", t("delivery_step"))
            reviewed_delivery(record, metadata, body, "QC")
            require_demo(self.root, record, body, self.document(args.id))
        visible = strip_fences(body)
        require(CHECKED.search(visible) and not UNCHECKED.search(visible), t("criteria_incomplete"))
        require(PLACEHOLDER not in visible, t("placeholders_left", marker=PLACEHOLDER))
        require(metadata["validation"].strip(), t("validation_missing"))
        require(re.fullmatch(r"(?:updated|unchanged): \S.*", metadata["architecture"], re.S),
                t("architecture_format"))
        self.check_architecture(metadata["architecture"], changed, self.policy)
        level, _ = self.assessment(record, changed, self.policy)
        level = highest_mode(level, metadata.get("mode", level))
        if level == "STRICT":
            strict_evidence(metadata)
            record.update({key: metadata[key] for key in STRICT_FIELDS})
        require(passing_validation(metadata["validation"]), t("delivery_validation"))
        revision = source_digest(self.root, self.document(args.id))
        role = record.get("role", "DEV")
        require_verified(record, revision, metadata, role)
        outcomes = record["checks"][role]["outcomes"]
        for key in record.get("required_outcomes", []):
            require(outcomes[key].startswith("PASS ") and not FAILED_RESULT.search(outcomes[key]),
                    "Required outcome incomplete: " + key)
        if record.get("plan", {}).get("discovery") == "delta":
            answers = require_answers(body, DELTA)
            for key in record.get("rules", {}):
                require(re.search(r"(?<![\w.-])" + re.escape(key) + r"(?![\w.-])", answers["BA.delta"]),
                        "Cite domain rule " + key)
        if record.get("rules"):
            rules = knowledge(self.root, self.policy)
            for key, old in record["rules"].items():
                require(key in rules and digest(rules[key]) == old, "Domain context changed. Reassess " + key)
        if self.policy.architecture + "/domain.json" in changed:
            knowledge(self.root, self.policy)
        if record.get("plan"):
            record["plan"] = classify(metadata["title"], record["scope"], self.policy,
                                      record["plan"]["intent"], level, record.get("milestone"),
                                      impacts=record["plan"].get("impacts", []))
        if record.get("quality_version") in (25, 26, 27, 28, 29, 210, 211) and "domain_discovery" in record:
            if record["quality_version"] in (26, 27, 28, 29, 210, 211):
                record["evidence_level"] = one_line(delivery_sections(body)["QC.review"], "evidence").split()[0]
            record["knowledge_proposal"] = knowledge_candidate(
                record, delivery_sections(body), knowledge(self.root, self.policy))
        record["prepared_sheet"] = task_text(metadata, body)
        record["prepared_source"] = revision
        record["outcomes"] = dict(technical="PASS", **outcomes)
        record["prepared_mode"] = level
        description = self.pr_description(record, metadata, body, level)
        check_credentials(description, "review")
        saved = self.save_pr_description(args.id, description)  # Before the record is deleted.
        record.update(status="closing", validation=metadata["validation"], architecture=metadata["architecture"],
                      prepared_at=now())
        if record.get("role") == "QC":
            freeze_stage(record, body, "QC")
        add_event(record, "prepare-close", owner=args.owner)
        path.unlink()
        output = public(record)
        output.update({"pr_description": saved} if saved else {"pr_description_text": description})
        if warnings:
            output["warnings"] = warnings
        return output

    def close(self, args, data):
        record = self.owned(data, args.id, args.owner)
        require(record["status"] == "closing", t("prepare_first"))
        require(not args.manual or args.merged_as, t("manual_needs_commit"))
        # Explicit --untracked-files: a user's status.showUntrackedFiles=no must not hide uncommitted work.
        require(not git(self.root, "status", "--porcelain", "--untracked-files=all"), t("worktree_dirty"))
        head = git(self.root, "rev-parse", "HEAD")
        target = record["target"]
        refs = [head, target]
        if args.merged_as:
            commit = git(self.root, "rev-parse", "--verify", args.merged_as + "^{commit}")
            require(ancestor(self.root, commit, target), t("merged_as_off_target", commit=commit[:12], target=target))
            paths = self.task_paths(record, self.effective_base(record, head), head)
            method = "content" if self.content_matches(head, commit, paths) else "manual"
            require(method == "content" or args.manual, t("merged_as_mismatch", commit=commit[:12]))
            integrated = commit
            refs.append(commit)
        else:
            require(ancestor(self.root, head, target), t("not_integrated"))
            integrated, method = git(self.root, "rev-parse", target), "ancestry"
        self.scope_check(record)
        for ref in refs:
            require(not exists_at(self.root, ref, self.document(args.id)), t("document_on_ref", ref=ref))
        self.documents(ref=head)
        record.pop("prepared_sheet", None)
        record.update(status="done", head=head, integrated_at=integrated, integration=method, closed_at=now())
        add_event(record, "close", owner=args.owner, integration=method)
        return public(record)

    def cancel(self, args, data, report):
        record = data["tasks"].get(args.id)
        require(record, t("task_unknown", id=args.id))
        require(record["owner"] == args.owner, t("owner_mismatch"))
        require(record["status"] not in TERMINAL, t("task_terminal", id=args.id, status=record["status"]))
        require(args.reason.strip(), t("reason_required"))
        record.update(status="cancelled", reason=args.reason.strip(), closed_at=now())
        add_event(record, "cancel", owner=args.owner, reason=args.reason.strip())
        worktree = self.anchor / record["worktree"]
        if args.prune and worktree.is_dir() and worktree.resolve() != self.anchor.resolve():
            try:
                self.worktree_state(record, worktrees(self.root))
            except (ValueError, RuntimeError, OSError):
                # Cancellation releases the reservation even if cleanup is unsafe.
                report["warnings"].append(t("prune_off_branch", id=record["id"], branch=record["branch"]))
            else:
                policy = policy_in(worktree) or self.policy
                self.prune(record, worktree, report, policy.disposable if policy else set(DEFAULT_DISPOSABLE))
        report["task"] = public(record)
        return report

    # Sync after web merges ----------------------------------------------------------------------------------------

    def sync_remotes(self, tasks):
        remotes = set(git(self.anchor, "remote").splitlines())
        wanted = set()
        for record in tasks.values():
            if not isinstance(record, dict) or record.get("status") in TERMINAL:
                continue
            target = record.get("target", "")
            if target.startswith("refs/remotes/"):
                rest = target[len("refs/remotes/"):]
                wanted.update(remote for remote in remotes if rest.startswith(remote + "/"))
            elif target.startswith("refs/heads/"):
                name = "branch." + target[len("refs/heads/"):] + ".remote"
                remote = git(self.anchor, "config", "--get", name, check=False).stdout.strip()
                if remote in remotes:
                    wanted.add(remote)
        return wanted

    def fetch(self, remotes):
        """Fetch before taking the registry lock so a slow remote never blocks other agents."""
        command = ["git", "-C", str(self.anchor), "fetch", "--prune", "--quiet"]
        if remotes:
            command += ["--multiple", *sorted(remotes)]
        try:
            result = subprocess.run(command, text=True, encoding="utf-8", errors="replace", capture_output=True,
                                    timeout=120, env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))
        except subprocess.TimeoutExpired:
            return t("fetch_timeout")
        return t("fetch_failed", error=result.stderr.strip() or "?") if result.returncode else ""

    def sync(self, args, data, report):
        """Close tasks whose commits reached their target (for example a PR/MR merged on the web)."""
        synced = set()
        entries = worktrees(self.root)
        for task_id, record in sorted(data["tasks"].items()):
            try:
                if record["status"] in TERMINAL:
                    continue
                require(record["id"] == task_id and record["owner"] and record["target"],
                        t("registry_invalid", path=self.state))
                state = self.worktree_state(record, entries)
                if state == "present":
                    self.sync_task(args, data, report, task_id, record, synced)
                    continue
                if state == "missing" and record["status"] == "closing":
                    try:
                        self.close_missing(record, args.dry_run, report, synced)
                        continue
                    except (ValueError, OSError) as exc:
                        report["warnings"].append(t("sync_close_failed", id=task_id, error=exc))
                report["missing"].append(dict(id=task_id, owner=record["owner"], status=record["status"],
                                              target=record["target"], branch=record["branch"], worktree_state=state))
            except (ValueError, OSError, KeyError, TypeError, RuntimeError) as exc:
                report["warnings"].append(t("sync_skipped", id=task_id, error=exc))
        return report

    def close_missing(self, record, dry_run, report, synced):
        """A removed checkout has no index to verify. Require ancestry and immutable Git evidence."""
        ref = "refs/heads/" + record["branch"]
        head = git(self.root, "rev-parse", "--verify", ref + "^{commit}")
        base = record["base_oid"]
        require(head != base and ancestor(self.root, base, head), t("missing_proof"))
        target = record["target"]
        if target not in synced:
            self.fast_forward(target, report, dry_run)
            synced.add(target)
        integrated = git(self.root, "rev-parse", "--verify", target + "^{commit}")
        require(ancestor(self.root, head, integrated), t("not_integrated"))
        policy = self.policy_at(head)
        require(policy, t("base_policy"))
        self.documents(ref=head)
        document = self.document(record["id"], policy)
        for oid in (head, integrated):
            require(not exists_at(self.root, oid, document), t("document_on_ref", ref=oid))
        # Never infer a new base from the target after the checkout is gone.
        paths = split0(git(self.root, "diff", "--no-renames", "--name-only", "-z", base, head))
        outside = [name for name in paths if name != document
                   and not any(under(name, scope) for scope in record["scope"])]
        require(not outside, t("outside_scope", paths=", ".join(outside[:20])))
        self.check_prepared(record, set(paths) - {document}, policy, ref=head)
        require(self.worktree_state(record, worktrees(self.root)) == "missing"
                and git(self.root, "rev-parse", "--verify", ref) == head
                and git(self.root, "rev-parse", "--verify", target) == integrated, t("missing_proof"))
        entry = dict(id=record["id"], target=target, integration="ancestry")
        if dry_run:
            entry["dry_run"] = True
        else:
            record.pop("prepared_sheet", None)
            record.update(status="done", head=head, integrated_at=integrated, integration="ancestry", closed_at=now())
            add_event(record, "close", owner=record["owner"], integration="ancestry", worktree_state="missing")
        report["closed"].append(entry)

    def sync_task(self, args, data, report, task_id, record, synced):
        worktree = self.anchor / record["worktree"]
        target = record["target"]
        require(git(self.anchor, "rev-parse", "--verify", "-q", target + "^{commit}", check=False).returncode == 0,
                t("sync_target_gone", target=target))
        if target not in synced:
            synced.add(target)
            self.fast_forward(target, report, args.dry_run)
        flow = Workflow(worktree)
        head = git(worktree, "rev-parse", "HEAD")
        merged = head != record["base_oid"] and ancestor(self.anchor, head, target)
        if record["status"] != "closing":
            if merged:
                report["warnings"].append(t("sync_merged_open", id=task_id))
            return
        commit = None if merged or not flow.policy.detect_squash else flow.find_content_integration(record, head)
        if not merged and not commit:
            if not args.dry_run:
                flow.remember_base(record, flow.effective_base(record, head), head)
            report["pending"].append({"id": task_id, "reason": self.pending_reason(flow, record, head)})
            return
        entry = {"id": task_id, "target": target, "integration": "ancestry" if merged else "content"}
        if args.dry_run:
            entry["dry_run"] = True
            data = {"tasks": {task_id: deepcopy(record)}}
        try:
            # Same checks as `close`: clean worktree, scope, integration proof, task record absent.
            flow.close(argparse.Namespace(command="close", id=task_id, owner=record["owner"],
                                          merged_as=None if merged else commit, manual=False), data)
        except (ValueError, OSError, KeyError, TypeError) as exc:
            report["warnings"].append(t("sync_close_failed", id=task_id, error=exc))
            return
        report["closed"].append(entry)
        if args.prune and not args.dry_run:
            self.prune(record, worktree, report, flow.policy.disposable)

    def fast_forward(self, target, report, dry_run):
        """Move a local target branch to its upstream when PRs/MRs were merged remotely; fast-forward only."""
        if not target.startswith("refs/heads/"):
            return
        branch = target[len("refs/heads/"):]
        upstream = git(self.anchor, "rev-parse", "--symbolic-full-name", branch + "@{upstream}",
                       check=False).stdout.strip()
        remote = git(self.anchor, "rev-parse", "--verify", "-q", upstream + "^{commit}",
                     check=False).stdout.strip() if upstream else ""
        local = git(self.anchor, "rev-parse", target, check=False).stdout.strip()
        if not remote or not local or local == remote or ancestor(self.anchor, remote, local):
            return
        if not ancestor(self.anchor, local, remote):
            report["warnings"].append(t("ff_diverged", branch=branch, upstream=upstream))
            return
        checked_out = next((w["worktree"] for w in worktrees(self.anchor) if w.get("branch") == target), None)
        if checked_out and git(checked_out, "status", "--porcelain", "--untracked-files=all"):
            report["warnings"].append(t("ff_dirty", branch=branch))
            return
        if not dry_run:
            result = (git(checked_out, "merge", "--ff-only", "--quiet", upstream, check=False) if checked_out
                      else git(self.anchor, "fetch", "--quiet", ".", upstream + ":" + target, check=False))
            if result.returncode:
                report["warnings"].append(t("ff_failed", branch=branch, error=result.stderr.strip()))
                return
        report["fast_forwarded"].append({"branch": branch, "to": upstream, "dry_run": dry_run})

    def pending_reason(self, flow, record, head):
        target, branch = record["target"], record["branch"]
        paths = flow.task_paths(record, flow.effective_base(record, head), head)
        if flow.content_matches(head, target, paths):
            return t("pending_squash")
        upstream = git(self.anchor, "rev-parse", "--symbolic-full-name", branch + "@{upstream}",
                       check=False).stdout.strip()
        if not upstream:
            return t("pending_branch", branch=branch, target=target)
        remote = git(self.anchor, "rev-parse", "--verify", "-q", upstream + "^{commit}", check=False).stdout.strip()
        if not remote:
            return t("pending_deleted", upstream=upstream)
        unpushed = git(self.anchor, "rev-list", "--count", remote + ".." + head)
        if unpushed != "0":
            return t("pending_unpushed", count=unpushed, upstream=upstream)
        return t("pending_merge", upstream=upstream, target=target)

    def local_files(self, worktree, disposable):
        """Paths a removal would lose: changes, untracked files (whatever status.showUntrackedFiles says) and
        ignored files other than rebuildable caches."""
        found = [line[3:] for line in git(worktree, "status", "--porcelain", "--untracked-files=all").splitlines()]
        for line in git(worktree, "status", "--porcelain", "--ignored", "--untracked-files=normal").splitlines():
            name = line[3:].rstrip("/")
            if line.startswith("!! ") and not set(PurePosixPath(name).parts) & disposable:
                found.append(name)
        return found

    def remove_worktree(self, worktree):
        # Git's own cleanliness check in `worktree remove` honours status.showUntrackedFiles; pin it.
        return git(self.anchor, "-c", "status.showUntrackedFiles=all", "worktree", "remove", str(worktree),
                   check=False)

    def prune(self, record, worktree, report, disposable):
        """Remove a finished task's worktree and branch without force; keep anything that may hold work."""
        head = git(worktree, "symbolic-ref", "-q", "HEAD", check=False).stdout.strip()
        if head != "refs/heads/" + record["branch"]:  # Detached or switched: commits could become unreachable.
            report["warnings"].append(t("prune_off_branch", id=record["id"], branch=record["branch"]))
            return
        kept = self.local_files(worktree, disposable)
        if kept:
            report["warnings"].append(t("prune_kept", id=record["id"], files=", ".join(kept[:5])))
            return
        removed = self.remove_worktree(worktree)
        if removed.returncode:
            report["warnings"].append(t("prune_failed", id=record["id"], error=removed.stderr.strip()))
            return
        deleted = git(self.anchor, "branch", "-d", record["branch"], check=False)
        report["pruned"].append({"id": record["id"], "worktree": record["worktree"],
                                 "branch": record["branch"] if deleted.returncode == 0 else None})
        if deleted.returncode:
            report["warnings"].append(t("prune_branch_kept", id=record["id"], branch=record["branch"]))

    # Read-only review worktrees ---------------------------------------------------------------------------------

    def review_open(self, args, data):
        identifier(args.id)
        if args.owner:
            identifier(args.owner)
        reviews = data.setdefault("reviews", {})
        require(args.id.casefold() not in {key.casefold() for key in reviews}, t("review_exists", id=args.id))
        oid = git(self.root, "rev-parse", "--verify", args.ref + "^{commit}")
        relative = ".local/reviews/" + args.id
        destination = self.anchor / relative
        require(not destination.exists() and not destination.is_symlink(), t("path_exists", path=relative))
        require(not (self.anchor / ".local").is_symlink() and not destination.parent.is_symlink(), t("symlink_path"))
        require(git(self.anchor, "check-ignore", "-q", relative, check=False).returncode == 0,
                t("ignore_needed", pattern=".local/reviews/"))
        git(self.anchor, "worktree", "add", "--detach", str(destination), oid)
        record = {"id": args.id, "ref": args.ref, "oid": oid, "worktree": relative, "created_at": now()}
        if args.owner:
            record["owner"] = args.owner
        reviews[args.id] = record
        return dict(record, path=str(destination))

    def review_close(self, args, data):
        reviews = data.get("reviews", {})
        record = reviews.get(args.id)
        require(record, t("review_unknown", id=args.id))
        worktree = self.anchor / record["worktree"]
        require(record["worktree"] == ".local/reviews/" + identifier(args.id)
                and worktree.resolve() == worktree, t("review_changed"))
        if worktree.is_dir():
            matches = [entry for entry in worktrees(self.root) if entry["worktree"] == str(worktree)]
            require(len(matches) == 1 and "detached" in matches[0] and matches[0].get("HEAD") == record["oid"],
                    t("review_changed"))
            policy = policy_in(worktree) or self.policy
            kept = self.local_files(worktree, policy.disposable if policy else set(DEFAULT_DISPOSABLE))
            require(not kept, t("review_dirty", error=", ".join(kept[:5])))
            removed = self.remove_worktree(worktree)
            require(removed.returncode == 0, t("review_dirty", error=removed.stderr.strip()))
        del reviews[args.id]
        return {"removed": record}


def short(ref):
    for prefix in ("refs/heads/", "refs/remotes/"):
        if ref.startswith(prefix):
            return ref[len(prefix):]
    return ref


def age(stamp):
    try:
        then = datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        return "-"
    seconds = max(0, int((datetime.now(timezone.utc) - then).total_seconds()))
    for size, unit in ((86400, "d"), (3600, "h"), (60, "m")):
        if seconds >= size:
            return str(seconds // size) + unit
    return str(seconds) + "s"


def render_text(result):
    rows = [("ID", "STATUS", "OWNER", "BRANCH", "TARGET", "AGE", "SCOPE")]
    for task_id, record in result["tasks"].items():
        scope = record.get("scope") or ["-"]
        extra = " (+" + str(len(scope) - 1) + ")" if len(scope) > 1 else ""
        status = record["status"] + (" !" if record.get("problem") else "")
        if record.get("milestone"):
            status += " " + record["milestone"] + "/" + record["role"]
            if "business_review" in record:
                status += " BR=" + record["business_review"]["decision"]
            if "domain_discovery" in record:
                history = record["domain_discovery"]
                status += " DD=" + str(len(history) if isinstance(history, list) else history)
        rows.append((task_id, status, record.get("owner") or "-", record.get("branch", "-"),
                     short(record.get("target", "-")), age(record.get("created_at")), scope[0] + extra))
    widths = [max(len(row[index]) for row in rows) for index in range(len(rows[0]) - 1)]
    lines = ["  ".join(cell.ljust(width) for cell, width in zip(row, widths)) + "  " + row[-1] for row in rows]
    for task_id, record in result["tasks"].items():
        if record.get("problem"):
            lines.append("! " + task_id + ": " + record["problem"])
    for review_id, review in result["reviews"].items():
        lines.append("review " + review_id + ": " + review.get("ref", "?") + " -> " + review.get("worktree", "?"))
    for metadata in result["unregistered_tasks"]:
        lines.append("unregistered " + metadata["id"] + " (" + metadata["status"] + "): " + metadata["title"])
    for problem in result["problems"]:
        lines.append("! " + problem)
    if result["hidden_terminal"]:
        lines.append("(" + str(result["hidden_terminal"]) + " done/cancelled/released hidden; use --all)")
    return "\n".join(lines)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="workflow.py", description="Task, ownership and lean-docs helper for the agile-agent-workflow skill.",
        epilog="Run from the root of the main checkout or of a task worktree, or pass --repo before the command.")
    parser.add_argument("--repo", default=".", help="a directory inside the repository or task worktree")
    parser.add_argument("--version", action="version", version="%(prog)s " + __version__)
    commands = parser.add_subparsers(dest="command", metavar="command")
    commands.required = True
    brief = commands.add_parser("brief", help="print a discovery worksheet without creating a task or requiring Git")
    brief.add_argument("--milestone", type=str.upper, choices=MILESTONES, required=True)
    brief.add_argument("--lang", choices=LANGUAGES, help="worksheet language (default: AGILE_LANG or en)")
    note = commands.add_parser("seal", help="bind a first.md to the verbatim brief before disclosure")
    note.add_argument("--role", choices=("BA", "SA"), required=True)
    note.add_argument("--owner", required=True)
    note.add_argument("--brief", required=True)
    note.add_argument("--directory", required=True)
    route = commands.add_parser("route", help="recommend the smallest sufficient workflow")
    route.add_argument("--title", required=True)
    route.add_argument("--assessment", help="structured consequence JSON file")
    route.add_argument("--impact", choices=IMPACTS, action="append", default=[])
    route.add_argument("--scope", action="append", required=True)
    route.add_argument("--intent", choices=INTENTS, default="auto")
    route.add_argument("--mode", type=str.upper, choices=MODES)
    route.add_argument("--milestone", type=str.upper, choices=MILESTONES)
    rules = commands.add_parser("knowledge", help="read versioned domain decisions")
    rules.add_argument("--rule", action="append", default=[])
    reopen = commands.add_parser("reopen", help="restore a prepared task for fresh verification")
    reopen.add_argument("--id", required=True)
    reopen.add_argument("--owner", required=True)
    verify = commands.add_parser("verify", help="attest the actual validation result against current sources")
    verify.add_argument("--id", required=True)
    verify.add_argument("--owner", required=True)
    verify.add_argument("--result", choices=RESULTS, help="attest an observed result manually")
    verify.add_argument("--label", help="short safe name for the entire required suite")
    verify.add_argument("--run", nargs=argparse.REMAINDER, help="execute the remaining argv without a shell")
    verify.add_argument("--outcome", action="append", default=[])
    status = commands.add_parser("status", help="show open tasks and review worktrees")
    status.add_argument("--all", action="store_true", help="include done/cancelled/released tasks and event history")
    status.add_argument("--format", choices=("json", "text"), default="json")
    for name, text in (("start", "register a task and create its branch and worktree"),
                       ("adopt", "register a task for the current branch and worktree")):
        command = commands.add_parser(name, help=text)
        for field in ("id", "owner", "title", "base"):
            command.add_argument("--" + field, required=True)
        command.add_argument("--intent", choices=INTENTS, default="auto")
        command.add_argument("--rule", action="append", default=[])
        command.add_argument("--require-outcome", action="append", choices=OUTCOMES, default=[])
        command.add_argument("--assessment", help="structured consequence JSON file")
        command.add_argument("--impact", choices=IMPACTS, action="append", default=[])
        command.add_argument("--ba-note")
        command.add_argument("--sa-note")
        command.add_argument("--milestone", type=str.upper, choices=MILESTONES,
                             help="run the BA → SA → DEV → QC workflow for this increment")
        command.add_argument("--mode", type=str.upper, choices=MODES,
                             help="minimum review level for this change (default: STANDARD)")
        command.add_argument("--scope", action="append", required=True, help="file or directory; repeatable")
        command.add_argument("--shared-path", action="append", default=[],
                             help="explicitly share an exact tracked file with consenting tasks; repeatable")
        command.add_argument("--depends-on", action="append", default=[], help="closed task ID; repeatable")
        command.add_argument("--target", help="integration branch (default: the base when it is a branch)")
        if name == "start":
            command.add_argument("--kind", help="branch kind allowed by the policy (default: its default_kind)")
    check = commands.add_parser("check", help="validate the Markdown policy, and ownership/scope with --id")
    source = check.add_mutually_exclusive_group()
    source.add_argument("--ref", help="check a commit instead of the working tree")
    source.add_argument("--staged", action="store_true", help="check the index")
    check.add_argument("--id")
    check.add_argument("--owner")
    extend = commands.add_parser("extend", help="reserve additional paths for an open task")
    extend.add_argument("--id", required=True)
    extend.add_argument("--owner", required=True)
    extend.add_argument("--assessment", help="structured consequence JSON file")
    extend.add_argument("--impact", action="append", choices=IMPACTS, default=[])
    extend.add_argument("--scope", action="append", default=[], help="additional file or directory; repeatable")
    discovery = commands.add_parser("domain-discovery", help="BA records MVP discovery before proposing scope")
    discovery.add_argument("--id", required=True)
    discovery.add_argument("--owner", required=True)
    cross = commands.add_parser("cross-check", help="read the handoff and get a token for semantic review")
    cross.add_argument("--id", required=True)
    cross.add_argument("--owner", required=True)
    plan = commands.add_parser("qc-plan", help="export BA-only input or seal QC cases before independent MVP review")
    plan.add_argument("--id", required=True)
    plan.add_argument("--owner", required=True)
    plan.add_argument("--author")
    source = plan.add_mutually_exclusive_group(required=True)
    source.add_argument("--export", action="store_true")
    source.add_argument("--file")
    opinion = commands.add_parser("qc-review", help="review SA independently against the sealed plan")
    for flag in ("id", "owner", "author", "first"):
        opinion.add_argument("--" + flag, required=True)
    source = opinion.add_mutually_exclusive_group(required=True)
    source.add_argument("--export", action="store_true")
    source.add_argument("--file")
    review = commands.add_parser("business-review", help="SA reviews the business outcome before Dev")
    review.add_argument("--id", required=True)
    review.add_argument("--owner", required=True)
    review.add_argument("--decision", type=str.upper, choices=("PASS", "RETURN", "BLOCK"), required=True)
    review.add_argument("--reason", required=True, help="one-line justification, no sensitive information")
    review.add_argument("--to-owner", help="BA receiving a RETURN, required only for that decision")
    handoff = commands.add_parser("handoff", help="transfer a task to a new owner")
    handoff.add_argument("--id", required=True)
    handoff.add_argument("--from-owner", required=True)
    handoff.add_argument("--to-owner", required=True)
    handoff.add_argument("--to-role", type=str.upper, choices=ROLES, help="advance one role or return for rework")
    handoff.add_argument("--reason", help="required when returning to an earlier role")
    for command in (review, handoff):
        command.add_argument("--cause", choices=sorted(LESSONS), default="other", help="general return category")
    commands.add_parser("lessons", help="aggregate return categories and general review checks only")
    prepare = commands.add_parser("prepare-close", help="verify evidence and remove the task record")
    prepare.add_argument("--id", required=True)
    prepare.add_argument("--owner", required=True)
    close = commands.add_parser("close", help="mark an integrated task done")
    close.add_argument("--id", required=True)
    close.add_argument("--owner", required=True)
    close.add_argument("--merged-as", help="target commit that carries a squash/rebase/cherry-pick of the task")
    close.add_argument("--manual", action="store_true",
                       help="with --merged-as: record a manually verified integration whose files differ")
    cancel = commands.add_parser("cancel", help="release an unfinished task without deleting its work")
    cancel.add_argument("--id", required=True)
    cancel.add_argument("--owner", required=True)
    cancel.add_argument("--reason", required=True)
    cancel.add_argument("--prune", action="store_true", help="also remove a clean worktree and merged branch")
    release = commands.add_parser("release-stale", help="release a verified missing worktree without closing")
    for field in ("id", "owner", "reason"):
        release.add_argument("--" + field, required=True)
    release.add_argument("--dry-run", action="store_true")
    sync = commands.add_parser("sync", help="fetch and close tasks merged on the web")
    sync.add_argument("--no-fetch", action="store_true")
    sync.add_argument("--prune", action="store_true", help="remove clean worktrees and merged branches")
    sync.add_argument("--dry-run", action="store_true")
    review_open = commands.add_parser("review-open", help="create a detached read-only review worktree")
    review_open.add_argument("--id", required=True)
    review_open.add_argument("--ref", required=True)
    review_open.add_argument("--owner")
    review_close = commands.add_parser("review-close", help="remove a clean review worktree")
    review_close.add_argument("--id", required=True)
    return parser


def emit(value):
    print(json.dumps(value, ensure_ascii=False, indent=2))


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except AttributeError:  # pragma: no cover
            pass
    set_language(os.environ.get("AGILE_LANG", ""))
    args = build_parser().parse_args(argv)
    try:
        if args.command == "seal":
            directory = Path(args.directory)
            item = seal(args.role, args.owner, args.brief, directory / "first.md")
            write_text(directory / "receipt.json", json.dumps(item, ensure_ascii=False, indent=2) + "\n", "x")
            emit(item)
            return 0
        if args.command == "brief":
            print(delivery_body(args.milestone, args.lang or _language[0]), end="")
            return 0
        needs_policy = args.command in ("route", "knowledge", "verify", "reopen", "adopt", "extend",
                                        "domain-discovery", "cross-check", "qc-plan", "qc-review", "business-review", "handoff", "prepare-close", "close") or \
            (args.command == "check" and bool(args.id))
        workflow = Workflow(args.repo, policy_required=needs_policy)
        if workflow.policy and not os.environ.get("AGILE_LANG"):
            set_language(workflow.policy.language)
        if args.command in ("route", "start", "adopt", "extend"):
            consequences(args)
        if args.command == "route":
            require(args.title.strip(), t("title_required"))
            emit(classify(args.title, sorted({scope_path(p) for p in args.scope}), workflow.policy,
                          args.intent, args.mode, args.milestone, impacts=args.impact))
            return 0
        if args.command == "knowledge":
            rules = knowledge(workflow.root, workflow.policy)
            emit({key: rules[key] for key in args.rule} if args.rule else rules)
            return 0
        if args.command == "check":
            require(bool(args.id) == bool(args.owner), t("id_owner_pair"))
            warnings = workflow.documents(args.ref, args.staged)
            if args.id:
                with workflow.registry() as data:
                    record = workflow.owned(data, args.id, args.owner)
                    if record["status"] != "closing":
                        path = workflow.root / workflow.document(args.id)
                        require(path.is_file(), t("document_missing", path=workflow.document(args.id)))
                        metadata, _ = parse_task(read_text(path))
                        workflow.metadata_matches(record, metadata)
                    changed = workflow.scope_check(record)
                    level, triggers = workflow.assessment(record, changed, workflow.policy)
                    if record["status"] != "closing":
                        level = highest_mode(level, metadata.get("mode", level))
                    else:
                        level = record.get("prepared_mode", level)
                    print(t("mode_info", mode=level))
                    if record.get("milestone"):
                        print(t("delivery_status", milestone=record["milestone"], role=record["role"]))
                    if record.get("milestone") and "business_review" in record:
                        print(t("br_status", decision=record["business_review"]["decision"]))
                    if triggers:
                        print(t("mode_reason", paths=", ".join(triggers[:10])))
            for warning in warnings:
                print(t("warning") + warning, file=sys.stderr)
            print(t("check_ok_task") if args.id else t("check_ok"))
            return 0
        if args.command == "verify":
            require(bool(args.run) != bool(args.result), "Specify exactly one of --result or --run")
            if args.run:
                require(args.label and substantive(args.label), "Supply a safe --label before --run")
                # Release the registry lock during execution. An interrupted run invalidates the previous pass.
                with workflow.registry() as data:
                    record = workflow.owned(data, args.id, args.owner)
                    require(record["status"] != "closing" and record.get("role", "DEV") in ("DEV", "QC"),
                            "Verify from DEV or QC before closing")
                    workflow.scope_check(record)
                    role = record.get("role", "DEV")
                    initial = source_digest(workflow.root, workflow.document(args.id))
                    marker = dict(result="NOT_RUN", run=os.urandom(16).hex())
                    record.setdefault("checks", {})[role] = marker
                # Keep raw output local. Capture just the structured control identifiers.
                args.probes, args.states, args.visits = [], [], []
                current = record.get("quality_version") in (29, 210, 211)
                # Treat known skipped-test
                # summaries as incomplete even if the runner exits successfully.
                with tempfile.TemporaryFile() as stream:
                    run = subprocess.run(args.run, cwd=workflow.root, stdout=stream, stderr=subprocess.STDOUT)
                    stream.seek(0)
                    failed = incomplete = False
                    for line in stream:
                        text = line.decode("utf-8", "replace")
                        sys.stderr.write(text)
                        if current and text.startswith("AAW_PROBE "):
                            require(len(args.probes) < 6 and len(text) < 200, "Unexpected probe output")
                            args.probes.append(text.strip())
                        if record.get("quality_version") in (210, 211) and text.startswith("AAW_STATE "):
                            require(len(args.states) < 4 and len(text) < 65536, "Unexpected state output")
                            args.states.append(text.strip())
                        if record.get("quality_version") == 211 and text.startswith("AAW_VISIT "):
                            require(len(args.visits) < 4 and len(text) < 256, "Unexpected journey output")
                            args.visits.append(text.strip())
                        failed |= bool(FAILED_RUN.search(text)) or (current and text.startswith("AAW_GAP "))
                        incomplete |= bool(INCOMPLETE_RUN.search(text))
                with workflow.registry() as data:
                    record = workflow.owned(data, args.id, args.owner)
                    require(record.get("role", "DEV") == role and record.get("checks", {}).get(role) == marker,
                            "Assignment or verification changed during execution")
                    args.result = "FAIL" if run.returncode or failed else ("SKIP" if incomplete else "PASS")
                    require(initial == source_digest(workflow.root, workflow.document(args.id)),
                            "Source changed while running checks. Rerun on stable inputs")
                    proof = workflow.verify(args, data)
                    require(proof["source"] == initial, "Source changed during verification")
                emit(proof)
                return int(args.result != "PASS")
        if args.command == "sync":
            report = {"closed": [], "missing": [], "pending": [], "fast_forwarded": [], "pruned": [], "warnings": []}
            if not args.no_fetch:
                problem = workflow.fetch(workflow.sync_remotes(workflow.peek_tasks()))
                if problem:
                    report["warnings"].append(problem)
                    # A failed fetch cannot supply fresh integration evidence. Keep every claim.
                    emit(report)
                    return 1
            with workflow.registry() as data:
                workflow.sync(args, data, report)
            emit(report)
            return 0
        with workflow.registry() as data:
            if args.command == "lessons":
                emit(review_summary(data["tasks"].values()))
                return 0
            if args.command == "status":
                result = workflow.status(data, args.all)
                print(render_text(result)) if args.format == "text" else emit(result)
                return 0
            if args.command in ("start", "adopt"):
                output = workflow.start(args, data)
            elif args.command == "reopen":
                output = workflow.reopen(args, data)
            elif args.command == "verify":
                output = workflow.verify(args, data)
            elif args.command == "extend":
                output = workflow.extend(args, data)
            elif args.command == "domain-discovery":
                output = workflow.domain_discovery(args, data)
            elif args.command == "cross-check":
                output = workflow.cross_check(args, data)
            elif args.command == "qc-plan":
                output = workflow.qc_plan(args, data)
            elif args.command == "qc-review":
                output = workflow.qc_review(args, data)
            elif args.command == "business-review":
                output = workflow.business_review(args, data)
            elif args.command == "handoff":
                output = workflow.handoff(args, data)
            elif args.command == "prepare-close":
                output = workflow.prepare_close(args, data)
            elif args.command == "close":
                output = workflow.close(args, data)
            elif args.command == "release-stale":
                output = workflow.release_stale(args, data)
            elif args.command == "cancel":
                output = workflow.cancel(args, data, {"pruned": [], "warnings": []})
            elif args.command == "review-open":
                output = workflow.review_open(args, data)
            else:
                output = workflow.review_close(args, data)
        emit(output)
        return 0
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(t("error") + str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
