import SpecEditor from "@/components/SpecEditor";

export const metadata = { title: "Mi negocio — CotizaSpec" };

export default function SpecPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Mi negocio</h1>
        <p className="mt-1 text-sm text-gray-500">
          Define aquí tu catálogo, precios, descuentos y condiciones comerciales.
          Esta especificación es la fuente única de verdad de todas tus cotizaciones.
        </p>
      </div>
      <SpecEditor />
    </div>
  );
}
