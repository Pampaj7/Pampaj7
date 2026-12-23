<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/header-dark-still.webp">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/header-light-still.webp">
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.webp">
    <img src="assets/header-light.webp" width="100%" alt="Leonardo Pampaloni, written in a 3D point cloud that collapses into a spiral galaxy, forms five faces and returns to the name">
  </picture>
</p>

**PhD fellow in AI at Aalborg University**, Visual Analysis and Perception Lab. I work on 3D vision: recovering stable geometry from noisy measurements, and working out what those measurements really tell us. Before this I was at MICC in Florence and at the Children's Hospital of Philadelphia.

[Email](mailto:leonardo.pampaloni29@gmail.com) · [LinkedIn](https://www.linkedin.com/in/leonardo-pampaloni-2737b0353/)

<img src="https://raw.githubusercontent.com/Pampaj7/Pampaj7/output/terminal.svg" width="100%" alt="A terminal listing my latest public commits and releases, next to a neural network turning noise, stereo, faces and coffee into depth, shape and papers">

<br>

<a href="https://github.com/Pampaj7/TETHER"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/tether-still.webp"><img align="right" width="420" src="assets/tether.webp" alt="Depth error on one surgical frame: 25.6 mm with a frozen stereo network, 13.5 mm after adding TETHER"></picture></a>

### [TETHER](https://github.com/Pampaj7/TETHER)

**Steadier depth for surgical robots.** Stereo networks look at one frame at a time, so their depth flickers. TETHER is a small add-on (155k parameters), trained once, that steadies a stereo network without retraining it. It improved all five we tested, including two it had never seen.

[Paper](https://arxiv.org/abs/2612.29012) · [Code](https://github.com/Pampaj7/TETHER)

<br clear="both">
<br>

<a href="https://github.com/Pampaj7/FORMA"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/forma-still.webp"><img align="right" width="420" src="assets/forma.webp" alt="Two faces compared with the same reference: if size is kept face B is closer, if size is removed face A is closer"></picture></a>

### [FORMA](https://github.com/Pampaj7/FORMA)

**When are two faces alike?** It depends on whether size counts, and the usual alignment step decides that silently. FORMA makes the choice explicit. Its fastest version compares every pair among 10,000 face meshes in about a minute.

[Code and results](https://github.com/Pampaj7/FORMA)

<br clear="both">
<br>

<a href="https://github.com/Pampaj7/folio-releases"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/folio-still.webp"><img align="right" width="420" src="assets/folio.webp" alt="Folio showing a handwritten page with its library and pages panels"></picture></a>

### [Folio](https://github.com/Pampaj7/folio-releases)

**A handwriting notebook that stays on your device.** Pressure-sensitive ink, PDFs you can write on, and sync between your own devices. No account, no servers, no telemetry.

[Download](https://github.com/Pampaj7/folio-releases/releases/latest)

<br clear="both">
<br>

<img src="https://raw.githubusercontent.com/Pampaj7/Pampaj7/output/contributions.svg" width="100%" alt="Contributions of the last 26 weeks as an animated 3D landscape, with a ball hopping over the peaks">

<br>

### Help me find the global minimum

It is dark, and you only see the ground where the ball has been. Low is warm, high is blue. Pick a direction, submit the issue that opens, and the ball takes one step. Whoever reaches the bottom goes on the board, and a new landscape starts.

<img src="https://raw.githubusercontent.com/Pampaj7/Pampaj7/game/board.svg" width="100%" alt="A mostly dark loss landscape with a ball on it, the current loss and the names of the winners">

<p align="center">
<a href="https://github.com/Pampaj7/Pampaj7/issues/new?title=descend%3A+up-left&body=Just+press+the+green+button.+The+ball+moves+in+about+half+a+minute."><img src="assets/move-up-left.svg" width="84" alt="Move up and left"></a> <a href="https://github.com/Pampaj7/Pampaj7/issues/new?title=descend%3A+up-right&body=Just+press+the+green+button.+The+ball+moves+in+about+half+a+minute."><img src="assets/move-up-right.svg" width="84" alt="Move up and right"></a><br>
<a href="https://github.com/Pampaj7/Pampaj7/issues/new?title=descend%3A+down-left&body=Just+press+the+green+button.+The+ball+moves+in+about+half+a+minute."><img src="assets/move-down-left.svg" width="84" alt="Move down and left"></a> <a href="https://github.com/Pampaj7/Pampaj7/issues/new?title=descend%3A+down-right&body=Just+press+the+green+button.+The+ball+moves+in+about+half+a+minute."><img src="assets/move-down-right.svg" width="84" alt="Move down and right"></a>
</p>

<sub>The picture here can lag a few minutes. The reply to your move always shows the fresh one.</sub>

<br>

### Test your stereo matching

<img src="assets/stereogram.webp" width="100%" alt="Autostereogram: blue and amber noise that hides a 3D shape">

There is a shape in this noise. Relax your eyes, as if looking at something far behind the screen, until the two white dots become three. Then wait.

<details>
<summary>My eyes did not converge</summary>
<br>
<img src="assets/stereogram-solved.webp" width="100%" alt="The hidden shape: a face, recovered as a disparity map">

This is what plain block matching recovers from the picture above.
</details>

<br>

### Also

- **[Deep Green AI](https://github.com/Pampaj7/DeepGreen)**: how much energy the same neural networks use across seven language and framework stacks, measured over 210 training runs.
- **[Green AI: Which Programming Language Consumes the Most?](https://arxiv.org/abs/2501.14776)**: GREENS 2025, with Marini, Di Martino, Verdecchia and Vicario.
- **[Chromosome recognition](https://github.com/Pampaj7/ChromosomesRecognition)**: deep learning for reading karyotypes.
- **Open pull requests** to [DiffusionNet](https://github.com/nmwsharp/diffusion-net/pull/38) (a much faster gradient operator) and [SlicerMorph](https://github.com/SlicerMorph/SlicerMorph/pull/465) (a surface anomaly module).
