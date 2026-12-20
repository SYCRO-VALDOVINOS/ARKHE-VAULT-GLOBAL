const BLOCKLIST = [
  "vas a morir", "moriras", "cancer terminal",
  "ganaras la loteria", "fecha de muerte"
];

function norm(s) {
  return String(s).normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase();
}

export function aplicarMRA(texto, interaction_id, obra_ref = "") {
  const n = norm(texto);
  if (BLOCKLIST.some((b) => n.includes(b))) {
    throw new Error("MRA: contenido bloqueado por política ética");
  }
  const ref = obra_ref ? ` | Obra: ${obra_ref}` : "";
  return `${texto}\n\n[Lectura simbólica. No sustituye terapia, medicina ni asesoría profesional. ID: ${String(interaction_id).slice(0,12)}${ref}]`;
}
