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

# Tema PiStudio: marinho, grafite, azul elétrico e ciano; cantos arredondados
import re
T = "crates/rustudio-engine/src/theme.rs"
CORES = dict(BG=(9,14,28), PANEL=(14,22,42), PANEL_ALT=(31,43,70), PANEL_DARK=(10,17,34),
    MENU_BAR=(6,10,22), ACTIVE_TAB=(24,62,140), DIVIDER=(38,56,94), TEXT=(244,248,255),
    TEXT_DIM=(150,167,198), ACCENT=(20,110,255), SELECT=(0,205,245), SELECT_BG=(16,64,138),
    HOVER_BG=(30,48,84), HOVER_3D=(120,240,255), FAINT_BG=(18,28,52), DEVICE_BAR_BG=(6,10,22),
    DEVICE_PILL_BG=(24,36,62), INFO=(110,210,255))
MEDIDAS = {"CORNER_RADIUS_WINDOW: u8": "10", "CORNER_RADIUS_WIDGET: u8": "7",
    "ITEM_SPACING: [f32; 2]": "[7.0, 5.0]", "BUTTON_PADDING: [f32; 2]": "[9.0, 4.0]",
    "TAB_BAR_HEIGHT: f32": "30.0", "DOCK_SEPARATOR_WIDTH: f32": "4.0"}
src = Path(T).read_text(encoding="utf-8")
def const(name, value):
    global src
    src, n = re.subn(rf"(pub const {re.escape(name)} = )[^;\n]*(?:; 2\])?[^;\n]*;", lambda m: m[1] + value + ";", src, count=1)
    if n != 1:
        raise SystemExit("Constante não encontrada: " + name)
for k, v in CORES.items():
    const(k + ": Color32", "Color32::from_rgb%s" % str(v).replace(" ", ""))
for k, v in MEDIDAS.items():
    const(k, v)
Path(T).write_text(src, encoding="utf-8")

# Layout PiStudio (celular deitado): painéis à esquerda, ferramentas no topo como antes
edit("crates/rustudio-core/src/mobile_layout.rs",
    "let mut cfg = Self::default_ergonomic_raw();\n        cfg.sanitize();\n",
    """let mut cfg = Self::default_ergonomic_raw();
        cfg.sanitize();
        for (id, h, v, x, y) in [
            ("drawers", AnchorH::Left, AnchorV::Top, 8.0, 52.0),
            ("view_cube", AnchorH::Right, AnchorV::Top, 10.0, 52.0),
        ] {
            if let Some(w) = cfg.widget_mut(id) {
                w.landscape = WidgetPlacement::new(h, v, x, y);
            }
        }
""")

# Ícone: pi com anel orbital ciano sobre azul-marinho
base = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
d = ImageDraw.Draw(base)
d.rounded_rectangle((32, 32, 992, 992), 220, fill="#0b1f4d", outline="#1e6bff", width=36)
d.rounded_rectangle((210, 270, 814, 390), 56, fill="#ffffff")
d.rounded_rectangle((320, 330, 440, 780), 56, fill="#22d3ee")
d.rounded_rectangle((590, 330, 710, 780), 56, fill="#22d3ee")
anel = Image.new("RGBA", base.size, (0, 0, 0, 0))
ImageDraw.Draw(anel).ellipse((90, 390, 934, 650), outline="#7df3ff", width=34)
anel = anel.rotate(22, resample=Image.BICUBIC)
base.alpha_composite(anel)
icons = Path("assets/icons")
for f in icons.glob("rustudio*.png"):
    base.resize(Image.open(f).size, Image.LANCZOS).save(f)
base.save(icons / "rustudio.ico", sizes=[(16, 16), (32, 32), (48, 48), (256, 256)])

Path("MODIFICACOES.md").write_text(
    "# PiStudio\n\nDerivado do rustudio (https://github.com/rustudio-org/rustudio), GPL-3.0.\n"
    "Modificado em 2026-12: nome, ícone, cores, cantos e layout da interface, identificador Android e atualização automática desativada.\n"
    "Créditos e licença originais preservados em CREDITS.md e LICENSE.\n", encoding="utf-8")
print("PiStudio aplicado.")
