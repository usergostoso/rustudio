<p align="center">
  <img src="pistudio-icone.png" width="180" alt="Ícone do PiStudio">
</p>

<h1 align="center">PiStudio</h1>

<p align="center"><b>Crie jogos no estilo Roblox direto do seu celular.</b></p>

<p align="center">
  <img src="https://img.shields.io/badge/Android-9%2B-146EFF?style=for-the-badge&logo=android&logoColor=white" alt="Android 9 ou mais novo">
  <img src="https://img.shields.io/badge/Luau-scripts-00CDF5?style=for-the-badge" alt="Scripts em Luau">
  <img src="https://img.shields.io/badge/Licença-GPL--3.0-0B1F4D?style=for-the-badge" alt="Licença GPL-3.0">
</p>

---

## ✨ Sobre

O **PiStudio** é um editor de jogos para Android. Monte mapas, edite objetos, escreva scripts e aperte **Play** para testar, tudo na tela do celular.

## 🚀 Recursos

| | Recurso | O que faz |
|---|---|---|
| 🧱 | **Construção** | Selecionar, mover, escalar e girar peças |
| 🗂️ | **Explorer e Properties** | Organizar objetos e mudar propriedades |
| 📜 | **Scripts** | Programar em Luau |
| ⛰️ | **Terreno** | Esculpir o mapa com pincéis |
| ▶️ | **Play** | Testar com personagem e física |
| 📦 | **Toolbox** | Buscar modelos para o jogo |
| 💾 | **Arquivos** | Abrir e salvar `.rbxl` e `.rbxm` |

## 🎨 Visual PiStudio

- 🔵 Tema azul-marinho, azul elétrico e ciano
- 🪐 Ícone próprio
- ⬅️ Menu de painéis na esquerda
- 🟦 Cantos arredondados e tela inicial reorganizada

## 📲 Como baixar

1. Abra a aba **Actions**.
2. Entre na última execução verde do **PiStudio APK**.
3. Em **Artifacts**, baixe o `pistudio-arm64-v8a`.
4. Extraia o ZIP e instale o APK.

> É preciso estar logado no GitHub para baixar. Os arquivos da aba Actions expiram em 14 dias.

## 🛠️ Como compilar

Abra **Actions → PiStudio APK → Run workflow**. A compilação pode levar cerca de 50 minutos.

## ❓ Perguntas

**Funciona em qual celular?** Android 9 ou mais novo, 64 bits (arm64).

**Posso perder meus projetos ao atualizar?** Sim, se precisar desinstalar. Salve uma cópia fora do app antes.

**É o Roblox Studio oficial?** Não. O PiStudio não é afiliado à Roblox Corporation.

---

<p align="center"><sub>Modificado a partir do <a href="https://github.com/rustudio-org/rustudio">rustudio</a> · <a href="CREDITS.md">Créditos</a> · <a href="LICENSE">GPL-3.0</a></sub></p>
S (Apple Silicon and Intel), iOS, Android, and Web (`wasm32`).

- **Windows:** data and caches live in `%LOCALAPPDATA%\rustudio`, settings
  in `%APPDATA%\rustudio`. Video playback is off. Requires the Microsoft
  Visual C++ 2015–2022 Redistributable (x64) if not already installed.
- **macOS:** data and settings live in `~/Library/Application Support/rustudio`,
  caches in `~/Library/Caches/rustudio`. Shortcuts follow Studio for Mac.
  Video playback needs `brew install libvpx opus`.
- **Android:** supports Vulkan and OpenGL ES 3, in-app APK updates, SAF file
  saving, and hardware USB/Bluetooth keyboards and mice.
- **iOS / iPadOS:** sideloadable universal `.ipa` with Files/Share Sheet
  import, hardware keyboard support, and background Team Create keepalive.

## Signing in

Everything above works signed out. To open your own places or private
assets, use the account button at the top right and choose **Sign in with
your browser**, or paste your `.ROBLOSECURITY` cookie. On desktop, rustudio
keeps the session in your system keyring (the Keychain on macOS); on hosted
[web.rustudio.org](https://web.rustudio.org), sign in with `.ROBLOSECURITY`
(stored locally in browser storage). See [docs/AUTH.md](docs/AUTH.md) and
[docs/WEB.md](docs/WEB.md).

## Docs

- [WEB.md](docs/WEB.md): browser build (WASM), self-hosting, and `web.rustudio.org` architecture
- [DEVELOPING.md](docs/DEVELOPING.md): workspace layout, command-line options and tests
- [AUTH.md](docs/AUTH.md): Roblox sign-in, session storage, and publishing
- [ENGINE-GAPS.md](docs/ENGINE-GAPS.md): engine API that's still missing
- [TEAMCREATE.md](docs/TEAMCREATE.md): Team Create
- [PROFILING.md](docs/PROFILING.md): profiler captures and the CLI that reads them
- [MATERIALS.md](docs/MATERIALS.md): where material textures come from
- [STUDIO-PANELS.md](docs/STUDIO-PANELS.md): panels and pop-out windows
- [UI-PARITY.md](docs/UI-PARITY.md): how the UI was matched to Studio

## Not affiliated with Roblox

rustudio is an independent project. It is not made, endorsed or supported
by Roblox Corporation. "Roblox" and "Roblox Studio" are trademarks of Roblox
Corporation.

This repository doesn't redistribute Roblox Studio or its content. Studio's
built-in content is downloaded from Roblox's own CDN onto your machine on
first launch.

## License

Licensed under the [GNU General Public License v3.0](LICENSE) (`GPL-3.0-only`).
Forks and derivative works must remain under GPL-3.0, preserve copyright and
license notices, and clearly state any changes made. Vendored crates in
`vendor/` keep their own licences.
