# Connect Claude to Unreal on your PC

Needs Unreal Engine 5.8 or later; its MCP (Claude connection) plugin is experimental.

1. **Get this repo on your PC.** Clone it to a simple folder such as `C:\GarageGame` (not directly in Documents) and switch to the branch `claude/friendly-edison-p78dt0`.
2. **Open that folder in Claude Code** in the Claude desktop app. Say: *"Read design/game-brief.md and docs/unreal-pc-setup.md, then help me set up the Unreal project."*
3. **Create the Unreal project** (Games > Blank, C++) with Claude's help, so it lands where this repo's rules expect it.
4. In Unreal, open **Edit > Plugins**, enable `ModelContextProtocol` and `AllToolsets`, then restart Unreal.
5. In Unreal's console, run these one at a time:
   - `ModelContextProtocol.StartServer`
   - `ModelContextProtocol.GenerateClientConfig ClaudeCode`
6. That writes `.mcp.json` next to the `.uproject` (on a Launcher install). Claude Code must be opened in the folder that holds it. Restart Claude Code and keep Unreal open.
7. Type `/mcp` in Claude Code: `unreal-mcp` should show as connected.

## For the Claude session on the PC
- Run `/setup-engine` with the installed Unreal version; `project.yaml` has no engine set yet.
- Build order is in the brief. Start at step 1. Save the Unreal project before and after bulk edits.
- Download models by hand from `design/model-sources.md` (Sketchfab needs a sign-in), and set up Git LFS before committing large ones.
