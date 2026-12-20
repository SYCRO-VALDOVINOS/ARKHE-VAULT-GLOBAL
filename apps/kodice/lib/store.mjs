import fs from "node:fs/promises";
import path from "node:path";

export function storePath() {
  return process.env.KODICE_STORE || path.join(process.cwd(), "data", "kodice-registros.jsonl");
}

export async function appendRegistro(registro) {
  const p = storePath();
  await fs.mkdir(path.dirname(p), { recursive: true });
  await fs.appendFile(p, JSON.stringify(registro) + "\n", "utf8");
}

export async function findByInteractionId(interaction_id) {
  const p = storePath();
  try {
    const content = await fs.readFile(p, "utf8");
    const lines = content.split("\n").filter(Boolean);
    for (let i = lines.length - 1; i >= 0; i--) {
      try {
        const r = JSON.parse(lines[i]);
        if (r.interaction_id === interaction_id) return r;
      } catch {}
    }
    return null;
  } catch (e) {
    if (e.code === "ENOENT") return null;
    throw e;
  }
}
