"""Transforma uma cópia do rustudio em PiStudio (modificação sob GPL-3.0)."""
from pathlib import Path
from PIL import Image, ImageDraw

def edit(path, old, new):
    p = Path(path); s = p.read_text(encoding="utf-8")
    if old not in s:
        raise SystemExit(f"Trecho não encontrado em {path}: {old}")
    p.write_text(s.replace(old, new), encoding="utf-8")

M = "tools/android/AndroidManifest.xml"
J = "tools/android/java/io/github/rippelz/rustudio/"
# Identidade do app (instala separado do RuStudio oficial)
edit(M, 'package="io.github.rippelz.rustudio"', 'package="br.tb.pistudio"')
edit(M, 'android:label="Rustudio"', 'android:label="PiStudio"')
edit(M, 'android:authorities="io.github.rippelz.rustudio.documents"', 'android:authorities="br.tb.pistudio.documents"')
edit(M, "active Rustudio 3D", "active PiStudio 3D")
edit(J + "RustudioDocumentsProvider.java", '"io.github.rippelz.rustudio.documents"', '"br.tb.pistudio.documents"')
edit(J + "RustudioDocumentsProvider.java", '"Rustudio"', '"PiStudio"')
edit(J + "RustudioActivity.java", '"Rustudio"', '"PiStudio"')
edit(J + "KeepAliveService.java", '"Rustudio session active"', '"PiStudio session active"')
# Nome nas telas
edit("src/start_page.rs", '"Rustudio"', '"PiStudio"')
edit("src/studio_actions.rs", '- Rustudio"', '- PiStudio"')
edit("src/studio_actions.rs", '"Rustudio".into()', '"PiStudio".into()')
edit("src/studio_actions.rs", '"rustudio".into()', '"PiStudio".into()')
edit("src/studio_actions.rs", 'RichText::new("rustudio")', 'RichText::new("PiStudio")')
edit("src/join_ui.rs", 'place_caption(""), "Rustudio"', 'place_caption(""), "PiStudio"')
edit("src/start_page.rs", "Welcome to Rustudio", "Welcome to PiStudio")
# Sem atualização automática, que traria o RuStudio original
for fn in ("fn check()", "fn check_android()"):
    sig = fn + " -> Result<Option<Release>, String> {"
    edit("src/update.rs", sig, sig + "\n    if true { return Ok(None); }")

# Ícone: letra pi branca e ciano sobre azul-marinho
base = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
d = ImageDraw.Draw(base)
d.rounded_rectangle((32, 32, 992, 992), 220, fill="#0b1f4d", outline="#1e6bff", width=36)
d.rounded_rectangle((210, 270, 814, 390), 56, fill="#ffffff")
d.rounded_rectangle((320, 330, 440, 780), 56, fill="#22d3ee")
d.rounded_rectangle((590, 330, 710, 780), 56, fill="#22d3ee")
icons = Path("assets/icons")
for f in icons.glob("rustudio*.png"):
    base.resize(Image.open(f).size, Image.LANCZOS).save(f)
base.save(icons / "rustudio.ico", sizes=[(16, 16), (32, 32), (48, 48), (256, 256)])

Path("MODIFICACOES.md").write_text(
    "# PiStudio\n\nDerivado do rustudio (https://github.com/rustudio-org/rustudio), GPL-3.0.\n"
    "Modificado em 2026-12: nome, ícone, identificador Android e atualização automática desativada.\n"
    "Créditos e licença originais preservados em CREDITS.md e LICENSE.\n", encoding="utf-8")
print("PiStudio aplicado.")
