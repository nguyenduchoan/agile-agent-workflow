import { emptyBook, decode } from "./family.mjs";

export const KEY = "gia-pha.so-thu.v1";

export function openBook(storage) {
  let data;
  try {
    storage ??= window.localStorage;
    const raw = storage.getItem(KEY);
    data = raw === null ? emptyBook() : decode(raw);
  } catch {
    throw Error("Không đọc được sổ. Đã dừng ghi để bảo vệ dữ liệu cũ. Hãy kiểm tra quyền lưu dữ liệu trang và thử mở lại.");
  }
  return {
    get data() { return data; },
    save(operation, ...args) {
      const proposed = operation(data, ...args);
      try {
        storage.setItem(KEY, JSON.stringify(proposed));
      } catch {
        throw Error("Chưa lưu được thay đổi. Sổ vẫn như cũ. Hãy kiểm tra dung lượng và quyền lưu của trình duyệt rồi thử lại.");
      }
      data = proposed;
    }
  };
}
