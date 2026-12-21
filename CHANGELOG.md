# Changelog

## 0.2.2 (unreleased)

- Ship the Profile schemas with their declared byte digests and validate the built wheel before generating the descriptor.
- Install the same digest-pinned public Core 1.4.0 wheel in the managed adapter environment that produces the reference Integration Input Set.
- Promote the independently accepted 0.2.2rc1 implementation with the stable package identity. See the [release notes](docs/releases/0.2.2.md).

## 0.2.1 - 2026-09-25

### Changed

- Published the post-migration `github.com/OrbitFabric:orbitfabric/openc3-cosmos@0.2.1` release identity and normalized current metadata.
- Replaced Git-based acquisition of the pinned Core dependency with a commit-addressed HTTPS source archive; the exact validated Core SHA remains unchanged.
- Preserved COSMOS projection behavior, the `0.1-candidate` Scenario Projection Accounting surface introduced by `v0.2.0`, and the target compatibility lane.

### Publication

- Published `v0.2.1` with its wheel, Release Descriptor and `SHA256SUMS`; indexed its exact Release Descriptor digest in the canonical Adapter Catalog.
- Preserved historical `v0.1.0` FAROTECH identity, `v0.2.0` intermediate release and accepted evidence without asserting a separate `v0.2.1` greenfield replay.

## 0.2.0 - 2026-09-21

- Emit the generic Result-owned Scenario Projection Accounting
  `0.1-candidate` artifact from existing adapter projection knowledge.
- Preserve complete exact-atom disposition, reasons and parent-local mapping
  associations.
- Keep COSMOS-specific projection plan and native artifacts unchanged.

## 0.1.0 - 2026-09-03

### Added

- canonical `orbitfabric-openc3-cosmos-adapter` product identity;
- Scenario-driven `verification_projection` as the initial declared operation;
- OpenC3 COSMOS v7.3.0 as the first validated downstream baseline;
- target-owned Projection Profile and Verification Projection Plan schemas;
- complete 21-area Integration Coverage declaration and user-facing matrix;
- canonical native COSMOS runtime acceptance with persistent Script Runner evidence;
- Adapter Manager installed lifecycle and provider-neutral release proof;
- consumer-facing Scenario Verification Projection example exercised from an installed wheel;
- role-separated User, Developer / Contributor and Maintainer / Publisher documentation.

### Scope

The first release intentionally does not add a generic mission-data `project` operation merely for symmetry with another adapter. The declared initial scope contains no known `NOT_IMPLEMENTED` gap.

### Migration note

The historical `OrbitFabric-OpenC3-COSMOS-PoC` remains evidence and regression reference. Experiment, G6 and G9 scaffolding is not part of the canonical product structure.

Historical note: source version `0.1.0` alone was only release-preparation metadata; the `v0.1.0` tag and GitHub Release were subsequently published on 2026-09-03 as separate lifecycle events.
