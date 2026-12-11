# 11. The work loop

> Propose a bounded piece of work, try it, then check and record the result. Proposing never counts as accepting.

```text
EQ-EXPANSION Work_{t⁺} = Propose(Frontier_t, Observations_t, a_t); Outcomes_{t⁺} = Construct_{ℛ_v}(Work_{t⁺}); δ = AssessAndRecord(Outcomes_{t⁺}, Rules)
```

An underscore marks a subscript. The full definitions, the symbols and the reasoning are in the paper ([paper/](../paper/README.md)).

See also: [10. Replay](10-replay.md) (previous), [12. Stopping](12-stopping.md) (next), [all fifteen statements](README.md).

---

From "The Attention Factory", version 6.21, Evolution Labs, 3 November 2026. Licensed under [CC BY 4.0](../LICENSE). Wording changes only through a [statement change proposal](../CONTRIBUTING.md#propose-a-change-to-a-statement).
