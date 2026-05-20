import QuoteForm from "@/components/QuoteForm";

export default function HomePage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Nueva cotización</h1>
        <p className="mt-1 text-sm text-gray-500">
          Describe lo que el cliente necesita en lenguaje natural. El sistema generará
          la cotización, la validará contra tu catálogo y producirá el PDF.
        </p>
      </div>
      <div className="card">
        <QuoteForm />
      </div>
    </div>
  );
}
