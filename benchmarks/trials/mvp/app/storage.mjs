import { emptyBook, parseBook } from './book.mjs'

export const key = 'so-gia-pha.thu-nghiem'
export class SaveRefused extends Error {}
export class NeedsReload extends Error {}

export function openBook(storage) {
  let source, current
  try {
    source = storage.getItem(key)
    current = source === null ? emptyBook() : parseBook(source)
  } catch {
    throw new NeedsReload('Không đọc được sổ. Hãy kiểm tra quyền lưu và dữ liệu của trình duyệt. Trang chưa ghi đè dữ liệu.')
  }

  let blocked = false
  function stop(message) {
    blocked = true
    throw new NeedsReload(message)
  }

  return {
    get book() { return current },
    save(next) {
      if (blocked) throw new NeedsReload('Hãy đọc lại sổ trước khi tiếp tục.')
      const encoded = JSON.stringify(next)
      let latest
      try {
        latest = storage.getItem(key)
      } catch {
        stop('Chưa lưu vì không đọc được bản hiện tại. Hãy đọc lại sổ.')
      }
      if (latest !== source) stop('Sổ đã thay đổi ở nơi khác. Hãy đọc lại trước khi sửa tiếp.')
      try {
        storage.setItem(key, encoded)
      } catch {
        throw new SaveRefused('Chưa lưu được. Sổ vẫn giữ bản cũ. Hãy kiểm tra quyền lưu hoặc dung lượng rồi thử lại.')
      }
      let check
      try {
        check = storage.getItem(key)
      } catch { /* A write may have succeeded even if reading fails. */ }
      if (check !== encoded) {
        stop('Chưa xác minh được lần lưu vừa rồi. Hãy đọc lại sổ và kiểm tra trước khi sửa tiếp.')
      }
      source = encoded
      current = next
    }
  }
}
