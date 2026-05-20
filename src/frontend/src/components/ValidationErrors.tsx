interface Props {
  errors: string[];
}

export default function ValidationErrors({ errors }: Props) {
  if (!errors.length) return null;

  return (
    <div className="rounded-lg border border-red-200 bg-red-50 p-4">
      <p className="mb-2 text-sm font-semibold text-red-800">
        La cotización no pudo generarse por los siguientes motivos:
      </p>
      <ul className="space-y-1">
        {errors.map((err, i) => (
          <li key={i} className="flex items-start gap-2 text-sm text-red-700">
            <span className="mt-0.5 shrink-0 font-bold">✗</span>
            <span>{err}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}
