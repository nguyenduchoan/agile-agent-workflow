import { blank, validate } from './model.js'

const key = 'so-gia-pha'

export function load(storage) {
  const raw = storage.getItem(key)
  return raw === null ? blank() : validate(JSON.parse(raw))
}

export function save(storage, candidate) {
  storage.setItem(key, JSON.stringify(validate(candidate)))
  return candidate
}
