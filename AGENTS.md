# Smart Wheel V3.0 repository instructions

- Keep this project independent of David's cardboard rover.
- Use millimeters for geometry and maintain source dimensions in config/assembly.json.
- Update docs/dimensions.md when evidence or assumptions change and docs/engineering.md when making a design decision.
- Regenerate the editable assembly and geometry report together. Review full-rotation clearances and shaft alignment when changing the drivetrain or stationary hardware.
- Preserve stationary motor housing, electronics and Hall sensor. Keep wheel, hub, coupling, output shaft and magnet on the rotating side.
- Keep the macro, configuration, engineering notes and reviewed native CAD under Git. Generate manufacturing STL files only after mechanical assembly approval.

## Parallel platform development
Read [PMP-001](docs/00-governance/PMP-001-Project-Master-Plan.md) and [DEV-001](docs/00-governance/DEV-001-Agent-Development-Rules.md) before starting. Use assigned PHS document and versioned ICDs. Preserve existing rover independence and current CAD/wiring baseline; ADR-002 is proposed only. Do not publish personal data, claim unrun tests, or send external communications without owner approval.
