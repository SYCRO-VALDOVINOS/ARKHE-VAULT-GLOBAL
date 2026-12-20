import http from "node:http";
import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { sellarInteraccion, verificarInteraccion } from "../lib/seal.mjs";
import { appendRegistro, findByInteractionId } from "../lib/store.mjs";
import { loadPublicKey, loadPrivateKey } from "../lib/keys.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const WEB_DIR = path.resolve(__dirname, "../web");

function json(res, code, body) {
  res.writeHead(code, { "Content-Type": "application/json" });
  res.end(JSON.stringify(body));
}

async function readBody(req) {
  let data = "";
  for await (const chunk of req) data += chunk;
  try { return JSON.parse(data || "{}"); } catch { return {}; }
}

const routes = {
  "GET /": async (req, res) => {
    const html = await fs.readFile(path.join(WEB_DIR, "index.html"), "utf8");
    res.writeHead(200, { "Content-Type": "text/html; charset=utf-8" });
    res.end(html);
  },
  "POST /api/seal": async (req, res) => {
    const { input, output, session_id } = await readBody(req);
    if (!output) return json(res, 400, { error: "Falta output" });
    const responsable = process.env.KODICE_RESPONSABLE_ID || "ARKHE-VALDOVINOS";
    const obra_ref = process.env.KODICE_OBRA_REF || "DEMO";
    const privateKey = loadPrivateKey();
    const r = sellarInteraccion({
      input: input ?? {},
      output,
      session_id: session_id || null,
      responsable, obra_ref, privateKey,
    });
    await appendRegistro(r);
    return json(res, 200, r);
  },
  "GET /api/verify": async (req, res, url) => {
    const iid = url.searchParams.get("interaction_id");
    if (!iid) return json(res, 400, { error: "Falta interaction_id" });
    const reg = await findByInteractionId(iid);
    if (!reg) return json(res, 404, { status: "NO_ENCONTRADO", interaction_id: iid });
    const publicKey = loadPublicKey();
    const v = verificarInteraccion(reg, publicKey);
    const status = v.hashValido && v.firmaValida ? "VERIFICADO" : "ALTERADO";
    return json(res, 200, {
      status, interaction_id: iid,
      timestamp: reg.timestamp, obra_ref: reg.obra_ref, responsable: reg.responsable,
      evidencia: {
        hash_valido: v.hashValido,
        firma_valida: v.firmaValida,
        hash_original: reg.hash_registro,
        hash_calculado: v.hashCalculado,
      },
      nota: "Evidencia técnica (SHA-256 + Ed25519). La valoración judicial corresponde a autoridad competente.",
    });
  },
};

const server = http.createServer(async (req, res) => {
  try {
    const url = new URL(req.url, `http://${req.headers.host}`);
    const key = `${req.method} ${url.pathname}`;
    const h = routes[key];
    if (!h) return json(res, 404, { error: "Not found", route: key });
    await h(req, res, url);
  } catch (e) {
    json(res, 500, { error: "Internal error", detail: e.message });
  }
});

const PORT = process.env.PORT || 8787;
server.listen(PORT, "127.0.0.1", () => {
  console.log(`KÓDICE V1.4 local server: http://127.0.0.1:${PORT}`);
  console.log("Recuerda configurar KODICE_PRIVATE_KEY_PEM y KODICE_PUBLIC_KEY_PEM en ENV.");
});
