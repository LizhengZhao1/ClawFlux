export function JsonPreview({ value }: { value: unknown }) {
  return (
    <pre className="max-h-96 overflow-auto rounded-xl border border-zinc-800 bg-zinc-950/50 p-3 text-xs text-zinc-200">
      {JSON.stringify(value, null, 2)}
    </pre>
  )
}

