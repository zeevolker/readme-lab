# EXP-007 — Renderer Diagnostics

Five controls narrow down where GitHub's Mermaid renderer stops producing a diagram. Each step keeps the previous connections and adds one feature group.

## Control A — Single edge

Two rectangular nodes establish the baseline.

```mermaid
flowchart TB
    A[Pulse] --> B[Echo]
```

## Control B — Cycle

A return edge closes the loop. The node shapes stay the same.

```mermaid
flowchart TB
    A[Pulse] --> B[Echo]
    B --> A
```

## Control C — Shapes and edge styles

A circle and a diamond replace the rectangles. Thick and dotted edges carry the same connections.

```mermaid
flowchart TB
    A((Pulse)) ==> B{Echo}
    B -.-> A
```

## Control D — Node styling

One class adds an explicit fill, stroke, and label color to Pulse.

```mermaid
flowchart TB
    A((Pulse)) ==> B{Echo}
    B -.-> A
    classDef signal fill:#fff0dc,stroke:#945022,color:#3a2116;
    class A signal;
```

## Control E — Cluster

A named subgraph groups the same nodes and edges.

```mermaid
flowchart TB
    subgraph S[Signal pair]
        A((Pulse)) ==> B{Echo}
        B -.-> A
    end
    classDef signal fill:#fff0dc,stroke:#945022,color:#3a2116;
    class A signal;
```

## Comparison

Compare the first failure with the preceding control to identify which additions need a closer look. A failure at the baseline leaves the later features untested on that page.

The opening flowchart in the public [jiep/mermaid-example README](https://github.com/jiep/mermaid-example/blob/main/README.md) is an external control. Its Markdown source contains a native Mermaid fence. Compare it in the same browser session to check whether a simple diagram elsewhere behaves the same way.

All five controls rendered locally with Mermaid 11.12.2 in Chrome, in the default and dark themes at 900 and 360 px. GitHub rendering for these five controls has yet to be verified.

[Original network specimen](README.md) · [Back to README Lab](../../README.md)
