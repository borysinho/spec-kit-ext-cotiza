"use client";

import { useEffect, useState, useCallback } from "react";
import { api, SpecSummary } from "@/lib/api";

export default function SpecEditor() {
  const [content, setContent] = useState("");
  const [summary, setSummary] = useState<SpecSummary | null>(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  const fetchSpec = useCallback(async () => {
    setLoading(true);
    try {
      const data = await api.getSpec();
      setContent(data.content);
      setSummary(data.parsed);
    } catch {
      setError("No se pudo cargar la spec del negocio.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchSpec();
  }, [fetchSpec]);

  async function handleSave() {
    setSaving(true);
    setError("");
    setSuccess("");
    try {
      const res = await api.updateSpec(content);
      setSuccess(
        `Spec guardada correctamente. Negocio: ${res.business_name} · ${res.catalog_count} ítems en catálogo.`
      );
      await fetchSpec();
    } catch (err: unknown) {
      const e = err as { detail?: string };
      setError(typeof e?.detail === "string" ? e.detail : "Error al guardar la spec.");
    } finally {
      setSaving(false);
    }
  }

  if (loading) {
    return <div className="py-8 text-center text-sm text-gray-500">Cargando spec…</div>;
  }

  return (
    <div className="space-y-4">
      {summary && (
        <div className="grid gap-3 sm:grid-cols-3">
          {[
            ["Negocio", summary.business_name],
            ["Ítems en catálogo", String(summary.catalog_count)],
            ["Reglas de precio", String(summary.price_rules_count)],
          ].map(([k, v]) => (
            <div key={k} className="card py-3">
              <p className="text-xs text-gray-500">{k}</p>
              <p className="mt-0.5 font-semibold text-gray-800">{v || "—"}</p>
            </div>
          ))}
        </div>
      )}

      <div>
        <label className="label">Contenido de tu business-spec.md</label>
        <textarea
          rows={28}
          className="input font-mono text-xs leading-relaxed"
          value={content}
          onChange={(e) => setContent(e.target.value)}
          placeholder="Pega aquí el contenido de tu business-spec.md o edítalo directamente…"
        />
      </div>

      {error && (
        <div className="rounded-lg border border-red-200 bg-red-50 p-3 text-sm text-red-700 whitespace-pre-wrap">
          {error}
        </div>
      )}
      {success && (
        <div className="rounded-lg border border-green-200 bg-green-50 p-3 text-sm text-green-700">
          {success}
        </div>
      )}

      <div className="flex gap-3">
        <button onClick={handleSave} disabled={saving} className="btn-primary">
          {saving ? "Guardando…" : "Guardar spec"}
        </button>
        <button onClick={fetchSpec} disabled={loading} className="btn-secondary">
          Recargar
        </button>
      </div>
    </div>
  );
}
