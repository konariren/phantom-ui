# FigJam flowchart rules

Draw with the Figma MCP `generate_diagram` tool, Mermaid `flowchart LR`. Load the `figma-generate-diagram` skill before the call.

1. **One frame = one flow.** Each flow is a `subgraph` with id `laneF`, `laneG`… and the title "F · Name". Flows go in the order the user travels.
2. **Screen = rectangle with its code**: `f1["F1 · Wishlist"]`. Code and name exactly as in brief.md.
3. **System check = diamond, no code**: `inStock{"Size in stock?"}`. It is not a screen.
4. **Start and end = ovals**: `start(["Opens the product"])`. Push, SMS, email = parallelogram: `push[/Push: back in stock/]`.
5. **Every arrow between screens is labelled** with the user's action in their words: `f1 -->|"tapped Remove"| f2`. Automatic steps have no label.
6. Entry points from the existing shop are nodes with their codes ("B2 · Product") outside the feature's frames.
7. Branches and error states come after the main path of the same flow.
8. Node ids in Latin camelCase; never `end`, `graph` or `subgraph`. No emoji, HTML or `\n` in labels; quote labels with symbols.
9. Colour sparingly, in the shop's style:
   ```
   classDef screen fill:#111111,stroke:#111111,color:#ffffff
   classDef decision fill:#ffffff,stroke:#e0001b,stroke-width:3px,color:#000000
   classDef edgeNode fill:#e0001b,stroke:#e0001b,color:#ffffff
   ```
10. After generating, check the nodes against the brief's screens table and put the board link in the brief.
11. To update the board, delete the old nodes with `use_figma` on the FigJam file (load `figma-use-figjam`), then generate into the same file.

## Example

```
flowchart LR
  start(["Opens a product"])
  b2["B2 · Product"]
  subgraph laneF["F · Wishlist"]
    signedIn{"Signed in?"}
    f1["F1 · Saved to wishlist"]
    f2["F2 · Wishlist"]
    f3["F3 · Empty wishlist"]
  end
  a5["A5 · Sign up"]
  start --> b2
  b2 -->|"tapped the heart"| signedIn
  signedIn -->|"yes"| f1
  signedIn -->|"no"| a5
  f1 -->|"tapped View wishlist"| f2
  f2 -->|"removed the last item"| f3
  f3 -->|"tapped Browse the drop"| b2
  class f1,f2,f3,b2,a5 screen
  class signedIn decision
  class start edgeNode
```
