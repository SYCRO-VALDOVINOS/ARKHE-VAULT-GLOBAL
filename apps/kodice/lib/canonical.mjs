import crypto from "node:crypto";

export function canonicalize(value) {
  if (value === null || typeof value !== "object") return JSON.stringify(value);
  if (Array.isArray(value)) return "[" + value.map(canonicalize).join(",") + "]";
  return "{" + Object.keys(value).sort()
    .map((k) => JSON.stringify(k) + ":" + canonicalize(value[k]))
    .join(",") + "}";
}

export function sha256Hex(data) {
  return crypto.createHash("sha256").update(data).digest("hex");
}
