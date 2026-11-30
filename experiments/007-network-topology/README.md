# EXP-007 — Network Topology

Can Mermaid turn a GitHub README into a visual composition built from relationships?

```mermaid
flowchart TB
    subgraph P["Pulse"]
        A(("Flare")) --> B("Drift")
        B --> C{"Shear"}
        C -.-> A
    end

    K{{"Interference"}}

    subgraph E["Echo"]
        D(("Echo")) --> F("Trace")
        F --> G{"Fold"}
        G -.-> D
    end

    C ==> K
    K ==> D
    B -.-> F
    G -.-> K
    K -.-> A

    classDef pulse fill:#fff0dc,stroke:#945022,color:#3a2116,stroke-width:1.5px;
    classDef echo fill:#ddf6ec,stroke:#216b60,color:#12352f,stroke-width:1.5px;
    classDef junction fill:#2b204a,stroke:#8e74d8,color:#ffffff,stroke-width:2px;
    class A,B,C pulse;
    class D,F,G echo;
    class K junction;
```

**Braided Signals.** Two short cycles share a junction. The thick path crosses the junction, while the dotted links return signals or carry them between layers.

## Method

The flowchart uses a top-to-bottom reading direction, two subgraphs, and seven nodes. Circles mark starting points, rounded nodes hold traces, diamonds redirect the path, and a hexagon marks the shared junction. Solid, dotted, and thick edges carry distinct roles. The node palettes are explicit, while cluster surfaces and edge colors use the renderer's theme.

## Findings

**Verified with Reliability Limitations.** In a later manual desktop check on GitHub in dark mode, the original diagram displayed all seven nodes and both clusters. The screenshot shows distinct node shapes, custom colors, and line styles. Manual interaction confirmed that zoom, pan, and reset worked in GitHub's native viewer.

Earlier manual and automated checks had shown “Unable to render rich display.” In both automated runs, all five [diagnostic controls](diagnostics.md) fell back to Mermaid source, including the two-node baseline. The original diagram also fell back. In the public comparison, two flowcharts and the Journey diagram fell back, while the Gantt chart rendered. The HTML page and viewer returned HTTP 200 in the controlled runs. Earlier automated attempts also recorded HTTP 503.

In local Chrome, Mermaid 11.12.2 rendered all seven labels, eleven edges, and both clusters in its default and dark themes at 900, 390, and 360 px. Node labels did not overlap, and the diagram did not overflow horizontally. The smallest apparent node text at 360 px was about 13.5 px. The lowest measured node-label contrast was 11.7:1.

## Limits

The cause of the earlier failures remains unverified. Mobile rendering, label readability, and viewer interaction on GitHub remain unverified. A narrower view can scale the whole diagram, including its labels. Graph positions are computed by the layout engine. [GitHub Mermaid support](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams#creating-mermaid-diagrams) · [Mermaid flowchart syntax](https://mermaid.js.org/syntax/flowchart.html)

## Source

The Mermaid fence is the complete specimen source. [Back to README Lab](../../README.md)
