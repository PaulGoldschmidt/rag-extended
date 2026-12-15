"""Interaktive Kommandozeilen-REPL für die LinuxLLMGuidance.

Lädt einmalig die Pipeline (Embeddings-Modell + Chroma + ChatOllama)
und beantwortet danach Fragen in einer Schleife. Strg+C oder Strg+D
beendet.
"""

from __future__ import annotations

import sys

from rag.pipeline import RAGPipeline


BANNER = """LinuxLLMGuidance — lokale KI-Assistenz
Quellen werden mit [Quelle N] zitiert. Strg+C oder Strg+D zum Beenden.
"""


def _system_summary(pipe: RAGPipeline) -> str:
    if not pipe._system_block:
        return "System-Block: aus"
    info = pipe.system_info
    bits = [info.os_name or info.os_family or "?"]
    if info.package_managers:
        bits.append("PM: " + ", ".join(info.package_managers))
    if info.shell:
        bits.append("Shell: " + info.shell)
    tag = " (override)" if info.overridden else ""
    return "System-Block: " + " | ".join(bits) + tag


def main() -> int:
    print("Initialisiere Pipeline (Embeddings, Vektorstore, Ollama) …")
    pipe = RAGPipeline()
    print(BANNER)
    print(_system_summary(pipe))
    print()

    try:
        while True:
            try:
                q = input("Frage> ").strip()
            except EOFError:
                print()
                break
            if not q:
                continue
            if q.lower() in {"quit", "exit", ":q"}:
                break
            try:
                ans = pipe.answer(q)
            except Exception as exc:  # noqa: BLE001
                print(f"Fehler bei der Beantwortung: {exc}")
                continue
            print()
            print(ans.text)
            print()
            print(
                f"[Latenz: {ans.latency_s:.2f}s | Chunks: {len(ans.sources)}"
                f"{' | System-Block' if pipe._system_block else ''}"
                f"{' | Alternativen-Gate' if ans.used_alternatives else ''}"
                f"{' | OS-Gate' if ans.used_os_recommender else ''}]"
            )
            print()
    except KeyboardInterrupt:
        print()

    print("Tschüss.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
