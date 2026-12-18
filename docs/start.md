# First connection

[Home](../README.md) · [Permissions](permissions.md) · [Troubleshooting](transport.md)

For a client that connects directly to the game, use the [direct JSON-RPC guide](direct-client.md). The instructions below use the bundled companion.

The Windows build includes `bin64/ghostprotocol.exe`. Its help text describes a command-line interface and an MCP server. The following is a proposed first check based on shipped help and client declarations. We have yet to test the sequence in a live session.

For Linux, see the [native Steam guide](https://github.com/tylerstraub/eve-frontier-linux/blob/main/guides/ghost-protocol.md) and [unpaired MCP observations](mcp.md#observed-before-pairing).

## 1. Check the game first

Use the game launcher to update. [Identify the game build](builds.md) and record it with the operating system and whether you are at character selection, docked or in space. Launch the game normally. Use only the companion supplied with that installation.

Look for **Settings → GHOST PROTOCOL**. Review the current terms yourself. The bundled preview directs research, evaluation and commercial users to contact Fenris. Server configuration and account state may affect whether the feature appears.

> [!WARNING]
> In the 3856649 settings handler, enabling **Allow external programs** after terms acceptance also selects **Blockchain inside the client** when the external-program setting becomes active. The client requests an immediate save. Disabling external programs does not restore the earlier blockchain choice in this handler. Check both settings before and after. Wallet permission is a separate decision.

## 2. Confirm discovery

From PowerShell in the game's `bin64` directory, check the installed help first.

```powershell
.\ghostprotocol.exe --help
.\ghostprotocol.exe list
```

Treat the output as private. If several clients appear, check the current help for `--pid` or `--character` and select the intended one explicitly. If no client appears, [check discovery](transport.md) before attempting to pair. On Proton, use the game's own environment. A working invocation from a separate Wine prefix has not been verified.

## 3. Choose what to allow

Choose an identifiable program name. Check `.\ghostprotocol.exe pair --help` for the current syntax and the `--scopes` option. For an observer, request only `observe` and check the prompt before approving. If the program name, character or permissions differ from what you expect, decline. A declined request can suppress further prompts for about three minutes.

The companion handles pairing material locally. Never paste it into chat, a support issue or a model prompt. If an integration asks you to share a pairing key, stop.

## 4. Inspect the catalog

The companion advertises `catalog` for the selected client. Use its local help to select the same approved program. Look for `commands` and `events`. Check [availability](../reference/api.md#command-available_commands) separately. If you only want to observe, begin with [these reads](observer.md). No movement, wallet access or writer lease is needed for that design.

## 5. Close the test

Stop the observer, review approved programs, revoke temporary access in game and verify both settings again. Record only the build, platform, game state and a sanitized result. [Share a finding](../CONTRIBUTING.md) without posting the raw catalog or session output.
