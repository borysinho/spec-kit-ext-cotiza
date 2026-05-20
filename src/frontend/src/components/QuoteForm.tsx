"use client";

import { useState } from "react";
import { api, GenerateQuoteResult } from "@/lib/api";
import ValidationErrors from "@/components/ValidationErrors";

interface Props {
  onSuccess?: (result: GenerateQuoteResult) => void;
}

export default function QuoteForm({ onSuccess }: Props) {
  const [request, setRequest] = useState("");
  const [clientName, setClientName] = useState("");
  const [clientNit, setClientNit] = useState("");
  const [clientContact, setClientContact] = useState("");
  const [includeProforma, setIncludeProforma] = useState(false);
  const [loading, setLoading] = useState(false);
  const [errors, setErrors] = useState<string[]>([]);
  const [result, setResult] = useState<GenerateQuoteResult | null>(null);
  const [generalError, setGeneralError] = useState("");

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setLoading(true);
    setErrors([]);
    setResult(null);
    setGeneralError("");

    try {
      const res = await api.generateQuote({
        request,
        client_name: clientName,
        client_nit: clientNit,
        client_contact: clientContact,
        include_proforma: includeProforma,
      });
      setResult(res);
      onSuccess?.(res);
    } catch (err: unknown) {
      const e = err as { detail?: { errors?: string[] } | string };
      if (
        e?.detail &&
        typeof e.detail === "object" &&
        Array.isArray(e.detail.errors)
      ) {
        setErrors(e.detail.errors);
      } else if (typeof e?.detail === "string") {
        setGeneralError(e.detail);
      } else {
        setGeneralError("Error inesperado. Verifica que el backend esté activo.");
      }
    } finally {
      setLoading(false);
    }
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      {/* Client info */}
      <div className="grid gap-4 sm:grid-cols-3">
        <div>
          <label className="label">Nombre del cliente</label>
          <input
            className="input"
            placeholder="Empresa o persona"
            value={clientName}
            onChange={(e) => setClientName(e.target.value)}
          />
        </div>
        <div>
          <label className="label">NIT / CI</label>
          <input
            className="input"
            placeholder="Opcional"
            value={clientNit}
            onChange={(e) => setClientNit(e.target.value)}
          />
        </div>
        <div>
          <label className="label">Contacto</label>
          <input
            className="input"
            placeholder="WhatsApp, correo…"
            value={clientContact}
            onChange={(e) => setClientContact(e.target.value)}
          />
        </div>
      </div>

      {/* Request */}
      <div>
        <label className="label">
          Solicitud del cliente{" "}
          <span className="font-normal text-gray-500">(en lenguaje natural)</span>
        </label>
        <textarea
          required
          minLength={10}
          maxLength={2000}
          rows={5}
          className="input resize-none"
          placeholder='Ej: "Quiero 10 caños PVC de 2 pulgadas y 20 codos para la misma medida"'
          value={request}
          onChange={(e) => setRequest(e.target.value)}
        />
        <p className="mt-1 text-right text-xs text-gray-400">
          {request.length} / 2 000 caracteres
        </p>
      </div>

      {/* Options */}
      <label className="flex items-center gap-3 text-sm text-gray-700 cursor-pointer">
        <input
          type="checkbox"
          className="h-4 w-4 rounded border-gray-300 text-brand focus:ring-brand"
          checked={includeProforma}
          onChange={(e) => setIncludeProforma(e.target.checked)}
        />
        También generar <strong>factura proforma</strong>
      </label>

      {/* Errors */}
      {errors.length > 0 && <ValidationErrors errors={errors} />}
      {generalError && (
        <div className="rounded-lg border border-orange-200 bg-orange-50 p-3 text-sm text-orange-800">
          {generalError}
        </div>
      )}

      {/* Result */}
      {result && (
        <div className="rounded-lg border border-green-200 bg-green-50 p-4">
          <p className="mb-3 text-sm font-semibold text-green-800">
            ¡Cotización {result.number} generada correctamente!
          </p>
          <div className="flex flex-wrap gap-3">
            <a
              href={result.download_url}
              target="_blank"
              rel="noopener noreferrer"
              className="btn-primary text-xs"
            >
              Descargar PDF
            </a>
            {result.proforma_url && (
              <a
                href={result.proforma_url}
                target="_blank"
                rel="noopener noreferrer"
                className="btn-secondary text-xs"
              >
                Descargar Proforma
              </a>
            )}
          </div>
        </div>
      )}

      <button type="submit" disabled={loading} className="btn-primary w-full justify-center">
        {loading ? (
          <>
            <svg className="h-4 w-4 animate-spin" viewBox="0 0 24 24" fill="none">
              <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
              <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8H4z" />
            </svg>
            Generando cotización…
          </>
        ) : (
          "Generar cotización"
        )}
      </button>
    </form>
  );
}
