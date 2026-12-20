import crypto from "node:crypto";
import { canonicalize, sha256Hex } from "./canonical.mjs";

export function sellarInteraccion({
  input, output, model_version = "kodice-v1.4",
  session_id = null, responsable, obra_ref, privateKey
}) {
  const timestamp = new Date().toISOString();
  const nonce = crypto.randomBytes(16).toString("hex"); // CSPRNG, no QRNG
  const sid = session_id || sha256Hex(`${timestamp}${responsable}${nonce}`);
  const interaction_id = sha256Hex(`${timestamp}${output}${model_version}${nonce}`);
  const input_hash = sha256Hex(canonicalize(input));
  const output_hash = sha256Hex(String(output));

  const base = {
    version: "V1.4-FORENSE",
    interaction_id,
    session_id: sid,
    input_hash,
    output_hash,
    timestamp,
    responsable,
    obra_ref,
  };

  const hash_registro = sha256Hex(canonicalize(base));
  const firma_operador = crypto.sign(
    null,
    Buffer.from(hash_registro, "hex"),
    privateKey
  ).toString("hex");

  return { ...base, hash_registro, firma_operador };
}

export function verificarInteraccion(registro, publicKey) {
  const base = {
    version: registro.version,
    interaction_id: registro.interaction_id,
    session_id: registro.session_id,
    input_hash: registro.input_hash,
    output_hash: registro.output_hash,
    timestamp: registro.timestamp,
    responsable: registro.responsable,
    obra_ref: registro.obra_ref,
  };
  const hashCalculado = sha256Hex(canonicalize(base));
  const hashValido = hashCalculado === registro.hash_registro;

  let firmaValida = false;
  try {
    firmaValida = crypto.verify(
      null,
      Buffer.from(registro.hash_registro, "hex"),
      publicKey,
      Buffer.from(registro.firma_operador, "hex")
    );
  } catch {
    firmaValida = false;
  }

  return { hashValido, firmaValida, hashCalculado };
}
