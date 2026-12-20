from base64 import b64encode
from pathlib import Path
import re

ROOT = Path(__file__).parent
html = (ROOT / "index.html").read_text(encoding="utf-8")
css = (ROOT / "styles.css").read_text(encoding="utf-8")
js = (ROOT / "script.js").read_text(encoding="utf-8")

html = html.replace(
    '<link rel="stylesheet" href="styles.css">',
    f"<style>\n{css}\n</style>",
)
html = html.replace(
    '<script src="script.js"></script>',
    f"<script>\n{js}\n</script>",
)

mime_types = {
    ".jpg": "image/jpeg",
    ".svg": "image/svg+xml",
    ".mp4": "video/mp4",
    ".vtt": "text/vtt",
    ".pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
}

for relative in sorted(set(re.findall(r'(?:assets|presentation)/[\w.-]+', html))):
    asset = ROOT / relative
    mime = mime_types.get(asset.suffix)
    if not mime or not asset.is_file():
        continue
    encoded = b64encode(asset.read_bytes()).decode("ascii")
    uri = f"data:{mime};base64,{encoded}"
    if asset.suffix in {".mp4", ".vtt"}:
        html = html.replace(f'src="{relative}"', f'data-embedded-src="{uri}"')
    else:
        html = html.replace(f'"{relative}"', f'"{uri}"')

bootstrap = """
<script>
for (const item of document.querySelectorAll("[data-embedded-src]")) {
  const uri = item.dataset.embeddedSrc;
  const [metadata, encoded] = uri.split(",", 2);
  const mime = metadata.slice(5).split(";")[0];
  const binary = atob(encoded);
  const bytes = new Uint8Array(binary.length);
  for (let i = 0; i < binary.length; i++) bytes[i] = binary.charCodeAt(i);
  item.src = URL.createObjectURL(new Blob([bytes], { type: mime }));
}
document.querySelector("#tripVideo").load();
</script>
"""
html = html.replace("</body>", f"{bootstrap}</body>")
(ROOT / "Netherlands-Cultural-Tourism-All-in-One.html").write_text(
    html, encoding="utf-8"
)
print("Built Netherlands-Cultural-Tourism-All-in-One.html")
