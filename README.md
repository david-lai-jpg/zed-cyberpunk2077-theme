# Cyberpunk 2077 Theme for Zed

A Zed theme extension port of [`jwsandeman/cyberpunk2077-theme`](https://github.com/jwsandeman/cyberpunk2077-theme).

This repo is intentionally boring: one `extension.toml`, one Zed theme family, a deterministic builder, and the upstream VS Code theme snapshot used as input. No fake VS Code key cosplay. Zed gets Zed keys.

## Themes

- `Cyberpunk 2077`
- `Cyberpunk 2077 (Blur)`

## Install locally in Zed

1. Open the command palette in Zed.
2. Run `zed: install dev extension`.
3. Select this repo directory.
4. Open the theme selector with `theme selector: toggle`.
5. Pick `Cyberpunk 2077` or `Cyberpunk 2077 (Blur)`.

## Direct local theme install

If you only want the theme file and not the extension wrapper:

```sh
rtk cp themes/cyberpunk2077.json ~/.config/zed/themes/cyberpunk2077.json
```

Then reload Zed or reopen the theme selector.

## Rebuild

The theme is generated from `sources/vscode/cyberpunk2077-color-theme.json`:

```sh
rtk python3 scripts/build_zed_theme.py
```

The builder uses only Python's standard library.

## Zed-specific adaptation notes

- Output follows Zed theme schema `https://zed.dev/schema/themes/v0.2.0.json`.
- VS Code `colors` are mapped onto Zed's exposed `style` keys.
- VS Code TextMate token scopes are adapted to Zed Tree-sitter capture names like `keyword`, `string`, `comment.doc`, `variable.parameter`, and `punctuation.bracket`.
- Zed exposes `status_bar.background`, but not a status-bar-specific text/icon foreground. The original VS Code theme uses a bright yellow status bar with dark foreground; this Zed port keeps the status bar dark so global `text` and `icon` colors remain readable.
- VS Code underline-only token styles are dropped where Zed's theme schema has no equivalent syntax underline field.

## Files

```text
extension.toml
themes/cyberpunk2077.json
scripts/build_zed_theme.py
sources/vscode/cyberpunk2077-color-theme.json
LICENSE.txt
NOTICE.md
```

## Credits

Original VS Code theme: [jwsandeman/cyberpunk2077-theme](https://github.com/jwsandeman/cyberpunk2077-theme).

Original theme license is MIT; see `LICENSE.txt`.
