"use client";

import { useEffect, useState } from "react";
import { api, QuoteRecord } from "@/lib/api";

const STATUS_LABELS: Record<string, { label: string; classes: string }> = {
  borrador: { label: "Borrador", classes: "bg-gray-100 text-gray-700" },
  enviada: { label: "Enviada", classes: "bg-blue-100 text-blue-700" },
  aceptada: { label: "Aceptada", classes: "bg-green-100 text-green-700" },
  rechazada: { label: "Rechazada", classes: "bg-red-100 text-red-700" },
};

const STATUSES = ["", "borrador", "enviada", "aceptada", "rechazada"];

export default function HistoryPage() {
  const [quotes, setQuotes] = useState<QuoteRecord[]>([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState("");
  const [updatingId, setUpdatingId] = useState<string | null>(null);

  async function fetchQuotes() {
    setLoading(true);
    try {
      const data = await api.listQuotes(filter ? { status: filter } : undefined);
      setQuotes(data.quotes);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    fetchQuotes();
  }, [filter]); // eslint-disable-line react-hooks/exhaustive-deps

  async function changeStatus(id: string, status: string) {
    setUpdatingId(id);
    try {
      await api.updateQuoteStatus(id, status);
      setQuotes((prev) =>
        prev.map((q) => (q.id === id ? { ...q, status: status as QuoteRecord["status"] } : q))
      );
    } finally {
      setUpdatingId(null);
    }
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Historial</h1>
          <p className="mt-1 text-sm text-gray-500">
            Todas las cotizaciones generadas, con su estado actual.
          </p>
        </div>
        <select
          value={filter}
          onChange={(e) => setFilter(e.target.value)}
          className="input w-44"
        >
          {STATUSES.map((s) => (
            <option key={s} value={s}>
              {s ? STATUS_LABELS[s].label : "Todos los estados"}
            </option>
          ))}
        </select>
      </div>

      {loading ? (
        <div className="py-12 text-center text-sm text-gray-400">Cargando…</div>
      ) : quotes.length === 0 ? (
        <div className="card py-16 text-center text-sm text-gray-400">
          No hay cotizaciones aún.
        </div>
      ) : (
        <div className="overflow-hidden rounded-xl border border-gray-200 shadow-sm">
          <table className="min-w-full divide-y divide-gray-200 text-sm">
            <thead className="bg-gray-50">
              <tr>
                {["N°", "Fecha", "Cliente", "Estado", "Acciones"].map((h) => (
                  <th
                    key={h}
                    className="px-4 py-3 text-left text-xs font-semibold uppercase tracking-wide text-gray-500"
                  >
                    {h}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-100 bg-white">
              {quotes.map((q) => {
                const st = STATUS_LABELS[q.status] ?? STATUS_LABELS.borrador;
                return (
                  <tr key={q.id} className="hover:bg-gray-50">
                    <td className="px-4 py-3 font-mono font-semibold text-brand">
                      {q.number}
                    </td>
                    <td className="px-4 py-3 text-gray-600">
                      {new Date(q.created_at).toLocaleDateString("es-BO")}
                    </td>
                    <td className="px-4 py-3 text-gray-800">
                      {q.client_name || <span className="text-gray-400 italic">Sin nombre</span>}
                    </td>
                    <td className="px-4 py-3">
                      <select
                        value={q.status}
                        disabled={updatingId === q.id}
                        onChange={(e) => changeStatus(q.id, e.target.value)}
                        className={`rounded-full px-3 py-1 text-xs font-semibold border-0 cursor-pointer ${st.classes}`}
                      >
                        {STATUSES.slice(1).map((s) => (
                          <option key={s} value={s}>
                            {STATUS_LABELS[s].label}
                          </option>
                        ))}
                      </select>
                    </td>
                    <td className="px-4 py-3">
                      <a
                        href={api.quotePdfUrl(q.id)}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="text-brand hover:underline text-xs font-medium"
                      >
                        Ver PDF
                      </a>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
