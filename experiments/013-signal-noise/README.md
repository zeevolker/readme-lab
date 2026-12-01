<h1><picture><source media="(prefers-color-scheme: dark)" srcset="assets/signal-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/signal-light.svg"><img src="assets/signal-light.svg" width="960" alt="SIGNAL / NOISE"></picture></h1>
<p><img src="assets/transmission.svg" width="960" alt="01 / Transmission. An animated acid waveform crosses a ruled dark field."></p>
<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/noise-type-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/noise-type-light.svg"><img src="assets/noise-type-light.svg" width="960" alt="NOISE. Order is a temporary condition."></picture></p>

**Transmission archive** / Explore the system

<p align="left">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/noise-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/noise-light.svg"><img src="assets/noise-light.svg" width="306" alt="02 / Noise. Disturbance samples form a field of dots."></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/interference-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/interference-light.svg"><img src="assets/interference-light.svg" width="306" alt="03 / Interference. Overlapping signal phases deform nested orbits."></picture>
  <a href="#decode-transmission"><img src="assets/decode-link.svg" width="306" alt="04 / Go to Decode the Transmission"></a>
</p>

[Jump to Decode](#decode-transmission) · [View the static transmission](assets/transmission-static.svg)

<a name="decode-transmission"></a>

<h2><img src="assets/decode-heading.svg" width="960" alt="04 / Decode the Transmission"></h2>

Open any combination of samples to compare settings. Percentages refer to the amplitude multiplier applied to a fixed disturbance field.

<details open>
<summary><strong>100% noise</strong> — Maximum disturbance</summary>

<p><img src="assets/decode-100.svg" width="960" alt="Waveform at 100% disturbance amplitude."></p>

Maximum disturbance covers much of the underlying contour.

</details>

<details>
<summary><strong>75% noise</strong> — High disturbance</summary>

<p><img src="assets/decode-075.svg" width="960" alt="Waveform at 75% disturbance amplitude."></p>

The broad excursions begin to reconnect between bursts.

</details>

<details>
<summary><strong>50% noise</strong> — Interference</summary>

<p><img src="assets/decode-050.svg" width="960" alt="Waveform at 50% disturbance amplitude."></p>

Both the underlying contour and the disturbance are visible.

</details>

<details>
<summary><strong>25% noise</strong> — Low disturbance</summary>

<p><img src="assets/decode-025.svg" width="960" alt="Waveform at 25% disturbance amplitude."></p>

The slower waveform dominates while small variations remain.

</details>

<details>
<summary><strong>0% noise</strong> — Clear signal</summary>

<p><img src="assets/decode-000.svg" width="960" alt="Waveform at 0% disturbance amplitude."></p>

The three base harmonics appear without added disturbance.

</details>

<h2><img src="assets/surface-heading.svg" width="960" alt="05 / Signal Surface"></h2>

<img src="assets/signal-surface.svg" width="960" alt="A wireframe projects the same sampled surface as the STL mesh.">

[Open the native STL file viewer](signal-surface.stl) · [Open the static wireframe](assets/signal-surface.svg)

<details>
<summary><strong>Open embedded STL</strong></summary>

```stl
solid signal_surface
  facet normal -0.400617 0.370494 0.837998
    outer loop
      vertex 0.00000 0.00000 10.58968
      vertex 2.66667 0.00000 11.86452
      vertex 2.66667 2.55556 10.73466
    endloop
  endfacet
  facet normal -0.403342 0.373488 0.835357
    outer loop
      vertex 0.00000 0.00000 10.58968
      vertex 2.66667 2.55556 10.73466
      vertex 0.00000 2.55556 9.44709
    endloop
  endfacet
  facet normal -0.086218 0.124942 0.988411
    outer loop
      vertex 2.66667 0.00000 11.86452
      vertex 5.33333 0.00000 12.09713
      vertex 5.33333 2.55556 11.77409
    endloop
  endfacet
  facet normal -0.335799 0.380881 0.861492
    outer loop
      vertex 2.66667 0.00000 11.86452
      vertex 5.33333 2.55556 11.77409
      vertex 2.66667 2.55556 10.73466
    endloop
  endfacet
  facet normal -0.041274 -0.204951 0.977902
    outer loop
      vertex 5.33333 0.00000 12.09713
      vertex 8.00000 0.00000 12.20968
      vertex 8.00000 2.55556 12.74528
    endloop
  endfacet
  facet normal -0.339819 0.117946 0.933066
    outer loop
      vertex 5.33333 0.00000 12.09713
      vertex 8.00000 2.55556 12.74528
      vertex 5.33333 2.55556 11.77409
    endloop
  endfacet
  facet normal 0.252917 -0.231567 0.939367
    outer loop
      vertex 8.00000 0.00000 12.20968
      vertex 10.66667 0.00000 11.49170
      vertex 10.66667 2.55556 12.12168
    endloop
  endfacet
  facet normal 0.223108 -0.199955 0.954065
    outer loop
      vertex 8.00000 0.00000 12.20968
      vertex 10.66667 2.55556 12.12168
      vertex 8.00000 2.55556 12.74528
    endloop
  endfacet
  facet normal 0.321625 -0.180117 0.929578
    outer loop
      vertex 10.66667 0.00000 11.49170
      vertex 13.33333 0.00000 10.56906
      vertex 13.33333 2.55556 11.06423
    endloop
  endfacet
  facet normal 0.359307 -0.223364 0.906094
    outer loop
      vertex 10.66667 0.00000 11.49170
      vertex 13.33333 2.55556 11.06423
      vertex 10.66667 2.55556 12.12168
    endloop
  endfacet
  facet normal 0.480066 -0.162909 0.861973
    outer loop
      vertex 13.33333 0.00000 10.56906
      vertex 16.00000 0.00000 9.08389
      vertex 16.00000 2.55556 9.56688
    endloop
  endfacet
  facet normal 0.482761 -0.166589 0.859762
    outer loop
      vertex 13.33333 0.00000 10.56906
      vertex 16.00000 2.55556 9.56688
      vertex 13.33333 2.55556 11.06423
    endloop
  endfacet
  facet normal -0.094472 -0.087909 0.991639
    outer loop
      vertex 16.00000 0.00000 9.08389
      vertex 18.66667 0.00000 9.33794
      vertex 18.66667 2.55556 9.56449
    endloop
  endfacet
  facet normal 0.000881 -0.185708 0.982605
    outer loop
      vertex 16.00000 0.00000 9.08389
      vertex 18.66667 2.55556 9.56449
      vertex 16.00000 2.55556 9.56688
    endloop
  endfacet
  facet normal 0.030917 -0.033535 0.998959
    outer loop
      vertex 18.66667 0.00000 9.33794
      vertex 21.33333 0.00000 9.25541
      vertex 21.33333 2.55556 9.34120
    endloop
  endfacet
  facet normal 0.083118 -0.087998 0.992647
    outer loop
      vertex 18.66667 0.00000 9.33794
      vertex 21.33333 2.55556 9.34120
      vertex 18.66667 2.55556 9.56449
    endloop
  endfacet
  facet normal 0.244669 -0.046882 0.968473
    outer loop
      vertex 21.33333 0.00000 9.25541
      vertex 24.00000 0.00000 8.58172
      vertex 24.00000 2.55556 8.70543
    endloop
  endfacet
  facet normal 0.231790 -0.032637 0.972218
    outer loop
      vertex 21.33333 0.00000 9.25541
      vertex 24.00000 2.55556 8.70543
      vertex 21.33333 2.55556 9.34120
    endloop
  endfacet
  facet normal 0.262301 -0.000302 0.964986
    outer loop
      vertex 24.00000 0.00000 8.58172
      vertex 26.66667 0.00000 7.85687
      vertex 26.66667 2.55556 7.85767
    endloop
  endfacet
  facet normal 0.302646 -0.046084 0.951988
    outer loop
      vertex 24.00000 0.00000 8.58172
      vertex 26.66667 2.55556 7.85767
      vertex 24.00000 2.55556 8.70543
    endloop
  endfacet
  facet normal -0.260693 -0.008892 0.965381
    outer loop
      vertex 26.66667 0.00000 7.85687
      vertex 29.33333 0.00000 8.57698
      vertex 29.33333 2.55556 8.60052
    endloop
  endfacet
  facet normal -0.268352 -0.000302 0.963321
    outer loop
      vertex 26.66667 0.00000 7.85687
      vertex 29.33333 2.55556 8.60052
      vertex 26.66667 2.55556 7.85767
    endloop
  endfacet
  facet normal -0.326432 0.195743 0.924731
    outer loop
      vertex 29.33333 0.00000 8.57698
      vertex 32.00000 0.00000 9.51832
      vertex 32.00000 2.55556 8.97737
    endloop
  endfacet
  facet normal -0.139922 -0.009120 0.990120
    outer loop
      vertex 29.33333 0.00000 8.57698
      vertex 32.00000 2.55556 8.97737
      vertex 29.33333 2.55556 8.60052
    endloop
  endfacet
  facet normal -0.317960 0.353881 0.879585
    outer loop
      vertex 32.00000 0.00000 9.51832
      vertex 34.66667 0.00000 10.48229
      vertex 34.66667 2.55556 9.45412
    endloop
  endfacet
  facet normal -0.172290 0.203990 0.963693
    outer loop
      vertex 32.00000 0.00000 9.51832
      vertex 34.66667 2.55556 9.45412
      vertex 32.00000 2.55556 8.97737
    endloop
  endfacet
  facet normal -0.382425 0.338872 0.859603
    outer loop
      vertex 34.66667 0.00000 10.48229
      vertex 37.33333 0.00000 11.66865
      vertex 37.33333 2.55556 10.66120
    endloop
  endfacet
  facet normal -0.387188 0.344138 0.855368
    outer loop
      vertex 34.66667 0.00000 10.48229
      vertex 37.33333 2.55556 10.66120
      vertex 34.66667 2.55556 9.45412
    endloop
  endfacet
  facet normal -0.309912 0.125808 0.942405
    outer loop
      vertex 37.33333 0.00000 11.66865
      vertex 40.00000 0.00000 12.54559
      vertex 40.00000 2.55556 12.20443
    endloop
  endfacet
  facet normal -0.474048 0.322923 0.819146
    outer loop
      vertex 37.33333 0.00000 11.66865
      vertex 40.00000 2.55556 12.20443
      vertex 37.33333 2.55556 10.66120
    endloop
  endfacet
  facet normal -0.104257 -0.027745 0.994163
    outer loop
      vertex 40.00000 0.00000 12.54559
      vertex 42.66667 0.00000 12.82524
      vertex 42.66667 2.55556 12.89656
    endloop
  endfacet
  facet normal -0.249153 0.128150 0.959948
    outer loop
      vertex 40.00000 0.00000 12.54559
      vertex 42.66667 2.55556 12.89656
      vertex 40.00000 2.55556 12.20443
    endloop
  endfacet
  facet normal 0.483593 -0.278617 0.829765
    outer loop
      vertex 42.66667 0.00000 12.82524
      vertex 45.33333 0.00000 11.27109
      vertex 45.33333 2.55556 12.12919
    endloop
  endfacet
  facet normal 0.276443 -0.026810 0.960656
    outer loop
      vertex 42.66667 0.00000 12.82524
      vertex 45.33333 2.55556 12.12919
      vertex 42.66667 2.55556 12.89656
    endloop
  endfacet
  facet normal 0.555480 -0.373118 0.743119
    outer loop
      vertex 45.33333 0.00000 11.27109
      vertex 48.00000 0.00000 9.27776
      vertex 48.00000 2.55556 10.56090
    endloop
  endfacet
  facet normal 0.486952 -0.278023 0.827998
    outer loop
      vertex 45.33333 0.00000 11.27109
      vertex 48.00000 2.55556 10.56090
      vertex 45.33333 2.55556 12.12919
    endloop
  endfacet
  facet normal 0.360132 -0.354599 0.862882
    outer loop
      vertex 48.00000 0.00000 9.27776
      vertex 50.66667 0.00000 8.16480
      vertex 50.66667 2.55556 9.21500
    endloop
  endfacet
  facet normal 0.411160 -0.409030 0.814642
    outer loop
      vertex 48.00000 0.00000 9.27776
      vertex 50.66667 2.55556 9.21500
      vertex 48.00000 2.55556 10.56090
    endloop
  endfacet
  facet normal 0.041251 -0.133977 0.990126
    outer loop
      vertex 50.66667 0.00000 8.16480
      vertex 53.33333 0.00000 8.05370
      vertex 53.33333 2.55556 8.39950
    endloop
  endfacet
  facet normal 0.272181 -0.365753 0.890024
    outer loop
      vertex 50.66667 0.00000 8.16480
      vertex 53.33333 2.55556 8.39950
      vertex 50.66667 2.55556 9.21500
    endloop
  endfacet
  facet normal 0.157517 0.145526 0.976735
    outer loop
      vertex 53.33333 0.00000 8.05370
      vertex 56.00000 0.00000 7.62365
      vertex 56.00000 2.55556 7.24289
    endloop
  endfacet
  facet normal 0.394881 -0.123194 0.910435
    outer loop
      vertex 53.33333 0.00000 8.05370
      vertex 56.00000 2.55556 7.24289
      vertex 53.33333 2.55556 8.39950
    endloop
  endfacet
  facet normal -0.263672 0.244833 0.933024
    outer loop
      vertex 56.00000 0.00000 7.62365
      vertex 58.66667 0.00000 8.37725
      vertex 58.66667 2.55556 7.70665
    endloop
  endfacet
  facet normal -0.169521 0.145233 0.974767
    outer loop
      vertex 56.00000 0.00000 7.62365
      vertex 58.66667 2.55556 7.70665
      vertex 56.00000 2.55556 7.24289
    endloop
  endfacet
  facet normal -0.431578 0.191560 0.881502
    outer loop
      vertex 58.66667 0.00000 8.37725
      vertex 61.33333 0.00000 9.68283
      vertex 61.33333 2.55556 9.12748
    endloop
  endfacet
  facet normal -0.458106 0.225616 0.859789
    outer loop
      vertex 58.66667 0.00000 8.37725
      vertex 61.33333 2.55556 9.12748
      vertex 58.66667 2.55556 7.70665
    endloop
  endfacet
  facet normal -0.403294 0.140459 0.904227
    outer loop
      vertex 61.33333 0.00000 9.68283
      vertex 64.00000 0.00000 10.87219
      vertex 64.00000 2.55556 10.47522
    endloop
  endfacet
  facet normal -0.442815 0.190400 0.876164
    outer loop
      vertex 61.33333 0.00000 9.68283
      vertex 64.00000 2.55556 10.47522
      vertex 61.33333 2.55556 9.12748
    endloop
  endfacet
  facet normal 0.058745 0.134581 0.989160
    outer loop
      vertex 64.00000 0.00000 10.87219
      vertex 66.66667 0.00000 10.71382
      vertex 66.66667 2.55556 10.36612
    endloop
  endfacet
  facet normal 0.040395 0.153370 0.987343
    outer loop
      vertex 64.00000 0.00000 10.87219
      vertex 66.66667 2.55556 10.36612
      vertex 64.00000 2.55556 10.47522
    endloop
  endfacet
  facet normal -0.063994 0.024223 0.997656
    outer loop
      vertex 66.66667 0.00000 10.71382
      vertex 69.33333 0.00000 10.88487
      vertex 69.33333 2.55556 10.82282
    endloop
  endfacet
  facet normal -0.167307 0.132914 0.976904
    outer loop
      vertex 66.66667 0.00000 10.71382
      vertex 69.33333 2.55556 10.82282
      vertex 66.66667 2.55556 10.36612
    endloop
  endfacet
  facet normal -0.150240 -0.015647 0.988526
    outer loop
      vertex 69.33333 0.00000 10.88487
      vertex 72.00000 0.00000 11.29016
      vertex 72.00000 2.55556 11.33061
    endloop
  endfacet
  facet normal -0.187007 0.023845 0.982069
    outer loop
      vertex 69.33333 0.00000 10.88487
      vertex 72.00000 2.55556 11.33061
      vertex 69.33333 2.55556 10.82282
    endloop
  endfacet
  facet normal -0.269471 0.067460 0.960643
    outer loop
      vertex 72.00000 0.00000 11.29016
      vertex 74.66667 0.00000 12.03819
      vertex 74.66667 2.55556 11.85873
    endloop
  endfacet
  facet normal -0.194248 -0.015525 0.980830
    outer loop
      vertex 72.00000 0.00000 11.29016
      vertex 74.66667 2.55556 11.85873
      vertex 72.00000 2.55556 11.33061
    endloop
  endfacet
  facet normal 0.204349 0.032820 0.978348
    outer loop
      vertex 74.66667 0.00000 12.03819
      vertex 77.33333 0.00000 11.48120
      vertex 77.33333 2.55556 11.39547
    endloop
  endfacet
  facet normal 0.170751 0.069022 0.982894
    outer loop
      vertex 74.66667 0.00000 12.03819
      vertex 77.33333 2.55556 11.39547
      vertex 74.66667 2.55556 11.85873
    endloop
  endfacet
  facet normal 0.369085 -0.211630 0.904980
    outer loop
      vertex 77.33333 0.00000 11.48120
      vertex 80.00000 0.00000 10.39363
      vertex 80.00000 2.55556 10.99125
    endloop
  endfacet
  facet normal 0.149788 0.033149 0.988162
    outer loop
      vertex 77.33333 0.00000 11.48120
      vertex 80.00000 2.55556 10.99125
      vertex 77.33333 2.55556 11.39547
    endloop
  endfacet
  facet normal 0.343449 -0.333171 0.878089
    outer loop
      vertex 80.00000 0.00000 10.39363
      vertex 82.66667 0.00000 9.35061
      vertex 82.66667 2.55556 10.32026
    endloop
  endfacet
  facet normal 0.237972 -0.221166 0.945756
    outer loop
      vertex 80.00000 0.00000 10.39363
      vertex 82.66667 2.55556 10.32026
      vertex 80.00000 2.55556 10.99125
    endloop
  endfacet
  facet normal 0.277305 -0.358886 0.891237
    outer loop
      vertex 82.66667 0.00000 9.35061
      vertex 85.33333 0.00000 8.52089
      vertex 85.33333 2.55556 9.54997
    endloop
  endfacet
  facet normal 0.260731 -0.342480 0.902622
    outer loop
      vertex 82.66667 0.00000 9.35061
      vertex 85.33333 2.55556 9.54997
      vertex 82.66667 2.55556 10.32026
    endloop
  endfacet
  facet normal 0.442037 -0.154453 0.883599
    outer loop
      vertex 85.33333 0.00000 8.52089
      vertex 88.00000 0.00000 7.18684
      vertex 88.00000 2.55556 7.63355
    endloop
  endfacet
  facet normal 0.554683 -0.310804 0.771834
    outer loop
      vertex 85.33333 0.00000 8.52089
      vertex 88.00000 2.55556 7.63355
      vertex 85.33333 2.55556 9.54997
    endloop
  endfacet
  facet normal 0.094306 0.066327 0.993331
    outer loop
      vertex 88.00000 0.00000 7.18684
      vertex 90.66667 0.00000 6.93367
      vertex 90.66667 2.55556 6.76303
    endloop
  endfacet
  facet normal 0.306130 -0.163922 0.937771
    outer loop
      vertex 88.00000 0.00000 7.18684
      vertex 90.66667 2.55556 6.76303
      vertex 88.00000 2.55556 7.63355
    endloop
  endfacet
  facet normal -0.553681 0.267856 0.788473
    outer loop
      vertex 90.66667 0.00000 6.93367
      vertex 93.33333 0.00000 8.80625
      vertex 93.33333 2.55556 7.93809
    endloop
  endfacet
  facet normal -0.402485 0.060989 0.913393
    outer loop
      vertex 90.66667 0.00000 6.93367
      vertex 93.33333 2.55556 7.93809
      vertex 90.66667 2.55556 6.76303
    endloop
  endfacet
  facet normal -0.521095 0.348365 0.779167
    outer loop
      vertex 93.33333 0.00000 8.80625
      vertex 96.00000 0.00000 10.58968
      vertex 96.00000 2.55556 9.44709
    endloop
  endfacet
  facet normal -0.472281 0.283527 0.834604
    outer loop
      vertex 93.33333 0.00000 8.80625
      vertex 96.00000 2.55556 9.44709
      vertex 93.33333 2.55556 7.93809
    endloop
  endfacet
  facet normal -0.393330 0.426244 0.814621
    outer loop
      vertex 0.00000 2.55556 9.44709
      vertex 2.66667 2.55556 10.73466
      vertex 2.66667 5.11111 9.39749
    endloop
  endfacet
  facet normal -0.312788 0.343575 0.885506
    outer loop
      vertex 0.00000 2.55556 9.44709
      vertex 2.66667 5.11111 9.39749
      vertex 0.00000 5.11111 8.45554
    endloop
  endfacet
  facet normal -0.347531 0.290321 0.891592
    outer loop
      vertex 2.66667 2.55556 10.73466
      vertex 5.33333 2.55556 11.77409
      vertex 5.33333 5.11111 10.94195
    endloop
  endfacet
  facet normal -0.456563 0.412472 0.788300
    outer loop
      vertex 2.66667 2.55556 10.73466
      vertex 5.33333 5.11111 10.94195
      vertex 2.66667 5.11111 9.39749
    endloop
  endfacet
  facet normal -0.342207 -0.000585 0.939624
    outer loop
      vertex 5.33333 2.55556 11.77409
      vertex 8.00000 2.55556 12.74528
      vertex 8.00000 5.11111 12.74687
    endloop
  endfacet
  facet normal -0.541190 0.260359 0.799579
    outer loop
      vertex 5.33333 2.55556 11.77409
      vertex 8.00000 5.11111 12.74687
      vertex 5.33333 5.11111 10.94195
    endloop
  endfacet
  facet normal 0.225031 -0.152852 0.962288
    outer loop
      vertex 8.00000 2.55556 12.74528
      vertex 10.66667 2.55556 12.12168
      vertex 10.66667 5.11111 12.52761
    endloop
  endfacet
  facet normal 0.081946 -0.000620 0.996637
    outer loop
      vertex 8.00000 2.55556 12.74528
      vertex 10.66667 5.11111 12.52761
      vertex 8.00000 5.11111 12.74687
    endloop
  endfacet
  facet normal 0.361579 -0.194518 0.911824
    outer loop
      vertex 10.66667 2.55556 12.12168
      vertex 13.33333 2.55556 11.06423
      vertex 13.33333 5.11111 11.60940
    endloop
  endfacet
  facet normal 0.321959 -0.148523 0.935031
    outer loop
      vertex 10.66667 2.55556 12.12168
      vertex 13.33333 5.11111 11.60940
      vertex 10.66667 5.11111 12.52761
    endloop
  endfacet
  facet normal 0.472471 -0.262212 0.841437
    outer loop
      vertex 13.33333 2.55556 11.06423
      vertex 16.00000 2.55556 9.56688
      vertex 16.00000 5.11111 10.36325
    endloop
  endfacet
  facet normal 0.415669 -0.189755 0.889501
    outer loop
      vertex 13.33333 2.55556 11.06423
      vertex 16.00000 5.11111 10.36325
      vertex 13.33333 5.11111 11.60940
    endloop
  endfacet
  facet normal 0.000886 -0.147662 0.989038
    outer loop
      vertex 16.00000 2.55556 9.56688
      vertex 18.66667 2.55556 9.56449
      vertex 18.66667 5.11111 9.94603
    endloop
  endfacet
  facet normal 0.147734 -0.294248 0.944242
    outer loop
      vertex 16.00000 2.55556 9.56688
      vertex 18.66667 5.11111 9.94603
      vertex 16.00000 5.11111 10.36325
    endloop
  endfacet
  facet normal 0.083426 -0.019606 0.996321
    outer loop
      vertex 18.66667 2.55556 9.56449
      vertex 21.33333 2.55556 9.34120
      vertex 21.33333 5.11111 9.39149
    endloop
  endfacet
  facet normal 0.201457 -0.144635 0.968760
    outer loop
      vertex 18.66667 2.55556 9.56449
      vertex 21.33333 5.11111 9.39149
      vertex 18.66667 5.11111 9.94603
    endloop
  endfacet
  facet normal 0.231825 -0.027597 0.972366
    outer loop
      vertex 21.33333 2.55556 9.34120
      vertex 24.00000 2.55556 8.70543
      vertex 24.00000 5.11111 8.77796
    endloop
  endfacet
  facet normal 0.224174 -0.019174 0.974360
    outer loop
      vertex 21.33333 2.55556 9.34120
      vertex 24.00000 5.11111 8.77796
      vertex 21.33333 5.11111 9.39149
    endloop
  endfacet
  facet normal 0.302610 -0.048589 0.951875
    outer loop
      vertex 24.00000 2.55556 8.70543
      vertex 26.66667 2.55556 7.85767
      vertex 26.66667 5.11111 7.98812
    endloop
  endfacet
  facet normal 0.283889 -0.027203 0.958471
    outer loop
      vertex 24.00000 2.55556 8.70543
      vertex 26.66667 5.11111 7.98812
      vertex 24.00000 5.11111 8.77796
    endloop
  endfacet
  facet normal -0.267805 -0.063827 0.961357
    outer loop
      vertex 26.66667 2.55556 7.85767
      vertex 29.33333 2.55556 8.60052
      vertex 29.33333 5.11111 8.77019
    endloop
  endfacet
  facet normal -0.281087 -0.048924 0.958434
    outer loop
      vertex 26.66667 2.55556 7.85767
      vertex 29.33333 5.11111 8.77019
      vertex 26.66667 5.11111 7.98812
    endloop
  endfacet
  facet normal -0.139218 0.100636 0.985135
    outer loop
      vertex 29.33333 2.55556 8.60052
      vertex 32.00000 2.55556 8.97737
      vertex 32.00000 5.11111 8.71631
    endloop
  endfacet
  facet normal 0.020156 -0.066233 0.997601
    outer loop
      vertex 29.33333 2.55556 8.60052
      vertex 32.00000 5.11111 8.71631
      vertex 29.33333 5.11111 8.77019
    endloop
  endfacet
  facet normal -0.170116 0.256225 0.951530
    outer loop
      vertex 32.00000 2.55556 8.97737
      vertex 34.66667 2.55556 9.45412
      vertex 34.66667 5.11111 8.76597
    endloop
  endfacet
  facet normal -0.018523 0.101608 0.994652
    outer loop
      vertex 32.00000 2.55556 8.97737
      vertex 34.66667 5.11111 8.76597
      vertex 32.00000 5.11111 8.71631
    endloop
  endfacet
  facet normal -0.390698 0.319959 0.863123
    outer loop
      vertex 34.66667 2.55556 9.45412
      vertex 37.33333 2.55556 10.66120
      vertex 37.33333 5.11111 9.71386
    endloop
  endfacet
  facet normal -0.324643 0.245932 0.913304
    outer loop
      vertex 34.66667 2.55556 9.45412
      vertex 37.33333 5.11111 9.71386
      vertex 34.66667 5.11111 8.76597
    endloop
  endfacet
  facet normal -0.491338 0.194293 0.849022
    outer loop
      vertex 37.33333 2.55556 10.66120
      vertex 40.00000 2.55556 12.20443
      vertex 40.00000 5.11111 11.61961
    endloop
  endfacet
  facet normal -0.556671 0.288751 0.778936
    outer loop
      vertex 37.33333 2.55556 10.66120
      vertex 40.00000 5.11111 11.61961
      vertex 37.33333 5.11111 9.71386
    endloop
  endfacet
  facet normal -0.248164 0.155602 0.956139
    outer loop
      vertex 40.00000 2.55556 12.20443
      vertex 42.66667 2.55556 12.89656
      vertex 42.66667 5.11111 12.48067
    endloop
  endfacet
  facet normal -0.300239 0.212785 0.929828
    outer loop
      vertex 40.00000 2.55556 12.20443
      vertex 42.66667 5.11111 12.48067
      vertex 40.00000 5.11111 11.61961
    endloop
  endfacet
  facet normal 0.273503 -0.147839 0.950442
    outer loop
      vertex 42.66667 2.55556 12.89656
      vertex 45.33333 2.55556 12.12919
      vertex 45.33333 5.11111 12.52670
    endloop
  endfacet
  facet normal -0.017035 0.160603 0.986872
    outer loop
      vertex 42.66667 2.55556 12.89656
      vertex 45.33333 5.11111 12.52670
      vertex 42.66667 5.11111 12.48067
    endloop
  endfacet
  facet normal 0.473707 -0.356102 0.805477
    outer loop
      vertex 45.33333 2.55556 12.12919
      vertex 48.00000 2.55556 10.56090
      vertex 48.00000 5.11111 11.69071
    endloop
  endfacet
  facet normal 0.295899 -0.146817 0.943869
    outer loop
      vertex 45.33333 2.55556 12.12919
      vertex 48.00000 5.11111 11.69071
      vertex 45.33333 5.11111 12.52670
    endloop
  endfacet
  facet normal 0.408998 -0.419571 0.810359
    outer loop
      vertex 48.00000 2.55556 10.56090
      vertex 50.66667 2.55556 9.21500
      vertex 50.66667 5.11111 10.53816
    endloop
  endfacet
  facet normal 0.367618 -0.376034 0.850562
    outer loop
      vertex 48.00000 2.55556 10.56090
      vertex 50.66667 5.11111 10.53816
      vertex 48.00000 5.11111 11.69071
    endloop
  endfacet
  facet normal 0.281205 -0.274562 0.919532
    outer loop
      vertex 50.66667 2.55556 9.21500
      vertex 53.33333 2.55556 8.39950
      vertex 53.33333 5.11111 9.16256
    endloop
  endfacet
  facet normal 0.416473 -0.418013 0.807351
    outer loop
      vertex 50.66667 2.55556 9.21500
      vertex 53.33333 5.11111 9.16256
      vertex 50.66667 5.11111 10.53816
    endloop
  endfacet
  facet normal 0.397111 -0.063424 0.915576
    outer loop
      vertex 53.33333 2.55556 8.39950
      vertex 56.00000 2.55556 7.24289
      vertex 56.00000 5.11111 7.41992
    endloop
  endfacet
  facet normal 0.530713 -0.242491 0.812122
    outer loop
      vertex 53.33333 2.55556 8.39950
      vertex 56.00000 5.11111 7.41992
      vertex 53.33333 5.11111 9.16256
    endloop
  endfacet
  facet normal -0.169985 0.125436 0.977431
    outer loop
      vertex 56.00000 2.55556 7.24289
      vertex 58.66667 2.55556 7.70665
      vertex 58.66667 5.11111 7.37869
    endloop
  endfacet
  facet normal 0.015422 -0.069099 0.997491
    outer loop
      vertex 56.00000 2.55556 7.24289
      vertex 58.66667 5.11111 7.37869
      vertex 56.00000 5.11111 7.41992
    endloop
  endfacet
  facet normal -0.458010 0.226497 0.859608
    outer loop
      vertex 58.66667 2.55556 7.70665
      vertex 61.33333 2.55556 9.12748
      vertex 61.33333 5.11111 8.45412
    endloop
  endfacet
  facet normal -0.371396 0.118184 0.920922
    outer loop
      vertex 58.66667 2.55556 7.70665
      vertex 61.33333 5.11111 8.45412
      vertex 58.66667 5.11111 7.37869
    endloop
  endfacet
  facet normal -0.438841 0.231238 0.868301
    outer loop
      vertex 61.33333 2.55556 9.12748
      vertex 64.00000 2.55556 10.47522
      vertex 64.00000 5.11111 9.79465
    endloop
  endfacet
  facet normal -0.437190 0.229153 0.869686
    outer loop
      vertex 61.33333 2.55556 9.12748
      vertex 64.00000 5.11111 9.79465
      vertex 61.33333 5.11111 8.45412
    endloop
  endfacet
  facet normal 0.040139 0.189342 0.981090
    outer loop
      vertex 64.00000 2.55556 10.47522
      vertex 66.66667 2.55556 10.36612
      vertex 66.66667 5.11111 9.87292
    endloop
  endfacet
  facet normal -0.028351 0.257238 0.965932
    outer loop
      vertex 64.00000 2.55556 10.47522
      vertex 66.66667 5.11111 9.87292
      vertex 64.00000 5.11111 9.79465
    endloop
  endfacet
  facet normal -0.168666 0.040664 0.984834
    outer loop
      vertex 66.66667 2.55556 10.36612
      vertex 69.33333 2.55556 10.82282
      vertex 69.33333 5.11111 10.71730
    endloop
  endfacet
  facet normal -0.296888 0.180951 0.937611
    outer loop
      vertex 66.66667 2.55556 10.36612
      vertex 69.33333 5.11111 10.71730
      vertex 66.66667 5.11111 9.87292
    endloop
  endfacet
  facet normal -0.186896 -0.041797 0.981490
    outer loop
      vertex 69.33333 2.55556 10.82282
      vertex 72.00000 2.55556 11.33061
      vertex 72.00000 5.11111 11.43944
    endloop
  endfacet
  facet normal -0.261180 0.039823 0.964468
    outer loop
      vertex 69.33333 2.55556 10.82282
      vertex 72.00000 5.11111 11.43944
      vertex 69.33333 5.11111 10.71730
    endloop
  endfacet
  facet normal -0.193881 0.063384 0.978975
    outer loop
      vertex 72.00000 2.55556 11.33061
      vertex 74.66667 2.55556 11.85873
      vertex 74.66667 5.11111 11.69327
    endloop
  endfacet
  facet normal -0.094673 -0.042356 0.994607
    outer loop
      vertex 72.00000 2.55556 11.33061
      vertex 74.66667 5.11111 11.69327
      vertex 72.00000 5.11111 11.43944
    endloop
  endfacet
  facet normal 0.170159 0.107935 0.979488
    outer loop
      vertex 74.66667 2.55556 11.85873
      vertex 77.33333 2.55556 11.39547
      vertex 77.33333 5.11111 11.11386
    endloop
  endfacet
  facet normal 0.211901 0.063143 0.975249
    outer loop
      vertex 74.66667 2.55556 11.85873
      vertex 77.33333 5.11111 11.11386
      vertex 74.66667 5.11111 11.69327
    endloop
  endfacet
  facet normal 0.148745 -0.122313 0.981282
    outer loop
      vertex 77.33333 2.55556 11.39547
      vertex 80.00000 2.55556 10.99125
      vertex 80.00000 5.11111 11.30979
    endloop
  endfacet
  facet normal -0.072838 0.109241 0.991343
    outer loop
      vertex 77.33333 2.55556 11.39547
      vertex 80.00000 5.11111 11.30979
      vertex 77.33333 5.11111 11.11386
    endloop
  endfacet
  facet normal 0.235959 -0.254831 0.937755
    outer loop
      vertex 80.00000 2.55556 10.99125
      vertex 82.66667 2.55556 10.32026
      vertex 82.66667 5.11111 11.01472
    endloop
  endfacet
  facet normal 0.109145 -0.122950 0.986393
    outer loop
      vertex 80.00000 2.55556 10.99125
      vertex 82.66667 5.11111 11.01472
      vertex 80.00000 5.11111 11.30979
    endloop
  endfacet
  facet normal 0.263721 -0.311337 0.912973
    outer loop
      vertex 82.66667 2.55556 10.32026
      vertex 85.33333 2.55556 9.54997
      vertex 85.33333 5.11111 10.42145
    endloop
  endfacet
  facet normal 0.209908 -0.256393 0.943505
    outer loop
      vertex 82.66667 2.55556 10.32026
      vertex 85.33333 5.11111 10.42145
      vertex 82.66667 5.11111 11.01472
    endloop
  endfacet
  facet normal 0.566628 -0.239315 0.788455
    outer loop
      vertex 85.33333 2.55556 9.54997
      vertex 88.00000 2.55556 7.63355
      vertex 88.00000 5.11111 8.40922
    endloop
  endfacet
  facet normal 0.581192 -0.262654 0.770214
    outer loop
      vertex 85.33333 2.55556 9.54997
      vertex 88.00000 5.11111 8.40922
      vertex 85.33333 5.11111 10.42145
    endloop
  endfacet
  facet normal 0.306711 -0.152230 0.939550
    outer loop
      vertex 88.00000 2.55556 7.63355
      vertex 90.66667 2.55556 6.76303
      vertex 90.66667 5.11111 7.17709
    endloop
  endfacet
  facet normal 0.404371 -0.265635 0.875170
    outer loop
      vertex 88.00000 2.55556 7.63355
      vertex 90.66667 5.11111 7.17709
      vertex 88.00000 5.11111 8.40922
    endloop
  endfacet
  facet normal -0.398401 0.154383 0.904125
    outer loop
      vertex 90.66667 2.55556 6.76303
      vertex 93.33333 2.55556 7.93809
      vertex 93.33333 5.11111 7.50172
    endloop
  endfacet
  facet normal -0.119311 -0.158796 0.980076
    outer loop
      vertex 90.66667 2.55556 6.76303
      vertex 93.33333 5.11111 7.50172
      vertex 90.66667 5.11111 7.17709
    endloop
  endfacet
  facet normal -0.466605 0.319934 0.824574
    outer loop
      vertex 93.33333 2.55556 7.93809
      vertex 96.00000 2.55556 9.44709
      vertex 96.00000 5.11111 8.45554
    endloop
  endfacet
  facet normal -0.332516 0.158740 0.929642
    outer loop
      vertex 93.33333 2.55556 7.93809
      vertex 96.00000 5.11111 8.45554
      vertex 93.33333 5.11111 7.50172
    endloop
  endfacet
  facet normal -0.303626 0.411037 0.859570
    outer loop
      vertex 0.00000 5.11111 8.45554
      vertex 2.66667 5.11111 9.39749
      vertex 2.66667 7.66667 8.17545
    endloop
  endfacet
  facet normal -0.128244 0.239303 0.962438
    outer loop
      vertex 0.00000 5.11111 8.45554
      vertex 2.66667 7.66667 8.17545
      vertex 0.00000 7.66667 7.82012
    endloop
  endfacet
  facet normal -0.469026 0.352433 0.809818
    outer loop
      vertex 2.66667 5.11111 9.39749
      vertex 5.33333 5.11111 10.94195
      vertex 5.33333 7.66667 9.82977
    endloop
  endfacet
  facet normal -0.488387 0.376454 0.787249
    outer loop
      vertex 2.66667 5.11111 9.39749
      vertex 5.33333 7.66667 9.82977
      vertex 2.66667 7.66667 8.17545
    endloop
  endfacet
  facet normal -0.551455 0.179137 0.814744
    outer loop
      vertex 5.33333 5.11111 10.94195
      vertex 8.00000 5.11111 12.74687
      vertex 8.00000 7.66667 12.18498
    endloop
  endfacet
  facet normal -0.629344 0.310111 0.712571
    outer loop
      vertex 5.33333 5.11111 10.94195
      vertex 8.00000 7.66667 12.18498
      vertex 5.33333 7.66667 9.82977
    endloop
  endfacet
  facet normal 0.081937 -0.014397 0.996533
    outer loop
      vertex 8.00000 5.11111 12.74687
      vertex 10.66667 5.11111 12.52761
      vertex 10.66667 7.66667 12.56453
    endloop
  endfacet
  facet normal -0.137687 0.212695 0.967369
    outer loop
      vertex 8.00000 5.11111 12.74687
      vertex 10.66667 7.66667 12.56453
      vertex 8.00000 7.66667 12.18498
    endloop
  endfacet
  facet normal 0.321438 -0.158806 0.933519
    outer loop
      vertex 10.66667 5.11111 12.52761
      vertex 13.33333 5.11111 11.60940
      vertex 13.33333 7.66667 12.04414
    endloop
  endfacet
  facet normal 0.191515 -0.014178 0.981387
    outer loop
      vertex 10.66667 5.11111 12.52761
      vertex 13.33333 7.66667 12.04414
      vertex 10.66667 7.66667 12.56453
    endloop
  endfacet
  facet normal 0.401189 -0.319375 0.858515
    outer loop
      vertex 13.33333 5.11111 11.60940
      vertex 16.00000 5.11111 10.36325
      vertex 16.00000 7.66667 11.31394
    endloop
  endfacet
  facet normal 0.260618 -0.161910 0.951769
    outer loop
      vertex 13.33333 5.11111 11.60940
      vertex 16.00000 7.66667 11.31394
      vertex 13.33333 7.66667 12.04414
    endloop
  endfacet
  facet normal 0.150165 -0.237197 0.959785
    outer loop
      vertex 16.00000 5.11111 10.36325
      vertex 18.66667 5.11111 9.94603
      vertex 18.66667 7.66667 10.57760
    endloop
  endfacet
  facet normal 0.250545 -0.337543 0.907354
    outer loop
      vertex 16.00000 5.11111 10.36325
      vertex 18.66667 7.66667 10.57760
      vertex 16.00000 7.66667 11.31394
    endloop
  endfacet
  facet normal 0.203100 -0.069876 0.976662
    outer loop
      vertex 18.66667 5.11111 9.94603
      vertex 21.33333 5.11111 9.39149
      vertex 21.33333 7.66667 9.57433
    endloop
  endfacet
  facet normal 0.343072 -0.225357 0.911875
    outer loop
      vertex 18.66667 5.11111 9.94603
      vertex 21.33333 7.66667 9.57433
      vertex 18.66667 7.66667 10.57760
    endloop
  endfacet
  facet normal 0.224035 -0.040108 0.973755
    outer loop
      vertex 21.33333 5.11111 9.39149
      vertex 24.00000 5.11111 8.77796
      vertex 24.00000 7.66667 8.88322
    endloop
  endfacet
  facet normal 0.250278 -0.069092 0.965706
    outer loop
      vertex 21.33333 5.11111 9.39149
      vertex 24.00000 7.66667 8.88322
      vertex 21.33333 7.66667 9.57433
    endloop
  endfacet
  facet normal 0.282576 -0.099818 0.954037
    outer loop
      vertex 24.00000 5.11111 8.77796
      vertex 26.66667 5.11111 7.98812
      vertex 26.66667 7.66667 8.25550
    endloop
  endfacet
  facet normal 0.228948 -0.040061 0.972614
    outer loop
      vertex 24.00000 5.11111 8.77796
      vertex 26.66667 7.66667 8.25550
      vertex 24.00000 7.66667 8.88322
    endloop
  endfacet
  facet normal -0.280823 -0.065289 0.957536
    outer loop
      vertex 26.66667 5.11111 7.98812
      vertex 29.33333 5.11111 8.77019
      vertex 29.33333 7.66667 8.94444
    endloop
  endfacet
  facet normal -0.248866 -0.100785 0.963280
    outer loop
      vertex 26.66667 5.11111 7.98812
      vertex 29.33333 7.66667 8.94444
      vertex 26.66667 7.66667 8.25550
    endloop
  endfacet
  facet normal 0.020183 0.041454 0.998937
    outer loop
      vertex 29.33333 5.11111 8.77019
      vertex 32.00000 5.11111 8.71631
      vertex 32.00000 7.66667 8.61026
    endloop
  endfacet
  facet normal 0.124061 -0.067501 0.989976
    outer loop
      vertex 29.33333 5.11111 8.77019
      vertex 32.00000 7.66667 8.61026
      vertex 29.33333 7.66667 8.94444
    endloop
  endfacet
  facet normal -0.018469 0.126610 0.991781
    outer loop
      vertex 32.00000 5.11111 8.71631
      vertex 34.66667 5.11111 8.76597
      vertex 34.66667 7.66667 8.43973
    endloop
  endfacet
  facet normal 0.063764 0.041378 0.997107
    outer loop
      vertex 32.00000 5.11111 8.71631
      vertex 34.66667 7.66667 8.43973
      vertex 32.00000 7.66667 8.61026
    endloop
  endfacet
  facet normal -0.324667 0.245649 0.913372
    outer loop
      vertex 34.66667 5.11111 8.76597
      vertex 37.33333 5.11111 9.71386
      vertex 37.33333 7.66667 9.02655
    endloop
  endfacet
  facet normal -0.213265 0.123718 0.969130
    outer loop
      vertex 34.66667 5.11111 8.76597
      vertex 37.33333 7.66667 9.02655
      vertex 34.66667 7.66667 8.43973
    endloop
  endfacet
  facet normal -0.569201 0.204073 0.796470
    outer loop
      vertex 37.33333 5.11111 9.71386
      vertex 40.00000 5.11111 11.61961
      vertex 40.00000 7.66667 10.96482
    endloop
  endfacet
  facet normal -0.574510 0.212578 0.790410
    outer loop
      vertex 37.33333 5.11111 9.71386
      vertex 40.00000 7.66667 10.96482
      vertex 37.33333 7.66667 9.02655
    endloop
  endfacet
  facet normal -0.296321 0.264636 0.917694
    outer loop
      vertex 40.00000 5.11111 11.61961
      vertex 42.66667 5.11111 12.48067
      vertex 42.66667 7.66667 11.74372
    endloop
  endfacet
  facet normal -0.272259 0.238828 0.932114
    outer loop
      vertex 40.00000 5.11111 11.61961
      vertex 42.66667 7.66667 11.74372
      vertex 40.00000 7.66667 10.96482
    endloop
  endfacet
  facet normal -0.017235 0.052172 0.998489
    outer loop
      vertex 42.66667 5.11111 12.48067
      vertex 45.33333 5.11111 12.52670
      vertex 45.33333 7.66667 12.39317
    endloop
  endfacet
  facet normal -0.227853 0.269792 0.935572
    outer loop
      vertex 42.66667 5.11111 12.48067
      vertex 45.33333 7.66667 12.39317
      vertex 42.66667 7.66667 11.74372
    endloop
  endfacet
  facet normal 0.289344 -0.253825 0.922959
    outer loop
      vertex 45.33333 5.11111 12.52670
      vertex 48.00000 5.11111 11.69071
      vertex 48.00000 7.66667 12.39352
    endloop
  endfacet
  facet normal -0.000131 0.052180 0.998638
    outer loop
      vertex 45.33333 5.11111 12.52670
      vertex 48.00000 7.66667 12.39352
      vertex 45.33333 7.66667 12.39317
    endloop
  endfacet
  facet normal 0.359486 -0.423044 0.831747
    outer loop
      vertex 48.00000 5.11111 11.69071
      vertex 50.66667 5.11111 10.53816
      vertex 50.66667 7.66667 11.83797
    endloop
  endfacet
  facet normal 0.196939 -0.259974 0.945319
    outer loop
      vertex 48.00000 5.11111 11.69071
      vertex 50.66667 7.66667 11.83797
      vertex 48.00000 7.66667 12.39352
    endloop
  endfacet
  facet normal 0.434426 -0.319457 0.842153
    outer loop
      vertex 50.66667 5.11111 10.53816
      vertex 53.33333 5.11111 9.16256
      vertex 53.33333 7.66667 10.13197
    endloop
  endfacet
  facet normal 0.495355 -0.393821 0.774292
    outer loop
      vertex 50.66667 5.11111 10.53816
      vertex 53.33333 7.66667 10.13197
      vertex 50.66667 7.66667 11.83797
    endloop
  endfacet
  facet normal 0.532920 -0.225737 0.815499
    outer loop
      vertex 53.33333 5.11111 9.16256
      vertex 56.00000 5.11111 7.41992
      vertex 56.00000 7.66667 8.12732
    endloop
  endfacet
  facet normal 0.575038 -0.290168 0.764940
    outer loop
      vertex 53.33333 5.11111 9.16256
      vertex 56.00000 7.66667 8.12732
      vertex 53.33333 7.66667 10.13197
    endloop
  endfacet
  facet normal 0.015441 -0.048170 0.998720
    outer loop
      vertex 56.00000 5.11111 7.41992
      vertex 58.66667 5.11111 7.37869
      vertex 58.66667 7.66667 7.50195
    endloop
  endfacet
  facet normal 0.220454 -0.260213 0.940048
    outer loop
      vertex 56.00000 5.11111 7.41992
      vertex 58.66667 7.66667 7.50195
      vertex 56.00000 7.66667 8.12732
    endloop
  endfacet
  facet normal -0.366176 0.203694 0.907978
    outer loop
      vertex 58.66667 5.11111 7.37869
      vertex 61.33333 5.11111 8.45412
      vertex 61.33333 7.66667 7.88081
    endloop
  endfacet
  facet normal -0.140500 -0.047698 0.988931
    outer loop
      vertex 58.66667 5.11111 7.37869
      vertex 61.33333 7.66667 7.88081
      vertex 58.66667 7.66667 7.50195
    endloop
  endfacet
  facet normal -0.429578 0.291919 0.854544
    outer loop
      vertex 61.33333 5.11111 8.45412
      vertex 64.00000 5.11111 9.79465
      vertex 64.00000 7.66667 8.92165
    endloop
  endfacet
  facet normal -0.355911 0.204564 0.911856
    outer loop
      vertex 61.33333 5.11111 8.45412
      vertex 64.00000 7.66667 8.92165
      vertex 61.33333 7.66667 7.88081
    endloop
  endfacet
  facet normal -0.028366 0.255305 0.966444
    outer loop
      vertex 64.00000 5.11111 9.79465
      vertex 66.66667 5.11111 9.87292
      vertex 66.66667 7.66667 9.19782
    endloop
  endfacet
  facet normal -0.097536 0.321725 0.941796
    outer loop
      vertex 64.00000 5.11111 9.79465
      vertex 66.66667 7.66667 9.19782
      vertex 64.00000 7.66667 8.92165
    endloop
  endfacet
  facet normal -0.300022 0.110525 0.947508
    outer loop
      vertex 66.66667 5.11111 9.87292
      vertex 69.33333 5.11111 10.71730
      vertex 69.33333 7.66667 10.41920
    endloop
  endfacet
  facet normal -0.404904 0.233534 0.884033
    outer loop
      vertex 66.66667 5.11111 9.87292
      vertex 69.33333 7.66667 10.41920
      vertex 66.66667 7.66667 9.19782
    endloop
  endfacet
  facet normal -0.261383 0.005771 0.965218
    outer loop
      vertex 69.33333 5.11111 10.71730
      vertex 72.00000 5.11111 11.43944
      vertex 72.00000 7.66667 11.42416
    endloop
  endfacet
  facet normal -0.350566 0.108509 0.930231
    outer loop
      vertex 69.33333 5.11111 10.71730
      vertex 72.00000 7.66667 11.42416
      vertex 69.33333 7.66667 10.41920
    endloop
  endfacet
  facet normal -0.094626 0.052780 0.994113
    outer loop
      vertex 72.00000 5.11111 11.43944
      vertex 74.66667 5.11111 11.69327
      vertex 74.66667 7.66667 11.55759
    endloop
  endfacet
  facet normal -0.049973 0.005972 0.998733
    outer loop
      vertex 72.00000 5.11111 11.43944
      vertex 74.66667 7.66667 11.55759
      vertex 72.00000 7.66667 11.42416
    endloop
  endfacet
  facet normal 0.210983 0.112264 0.971022
    outer loop
      vertex 74.66667 5.11111 11.69327
      vertex 77.33333 5.11111 11.11386
      vertex 77.33333 7.66667 10.81840
    endloop
  endfacet
  facet normal 0.266775 0.051096 0.962403
    outer loop
      vertex 74.66667 5.11111 11.69327
      vertex 77.33333 7.66667 10.81840
      vertex 74.66667 7.66667 11.55759
    endloop
  endfacet
  facet normal -0.073158 -0.056655 0.995710
    outer loop
      vertex 77.33333 5.11111 11.11386
      vertex 80.00000 5.11111 11.30979
      vertex 80.00000 7.66667 11.45520
    endloop
  endfacet
  facet normal -0.230814 0.111748 0.966559
    outer loop
      vertex 77.33333 5.11111 11.11386
      vertex 80.00000 7.66667 11.45520
      vertex 77.33333 7.66667 10.81840
    endloop
  endfacet
  facet normal 0.108727 -0.150490 0.982614
    outer loop
      vertex 80.00000 5.11111 11.30979
      vertex 82.66667 5.11111 11.01472
      vertex 82.66667 7.66667 11.40611
    endloop
  endfacet
  facet normal 0.018376 -0.056798 0.998217
    outer loop
      vertex 80.00000 5.11111 11.30979
      vertex 82.66667 7.66667 11.40611
      vertex 80.00000 7.66667 11.45520
    endloop
  endfacet
  facet normal 0.212612 -0.203752 0.955658
    outer loop
      vertex 82.66667 5.11111 11.01472
      vertex 85.33333 5.11111 10.42145
      vertex 85.33333 7.66667 10.96631
    endloop
  endfacet
  facet normal 0.160900 -0.149415 0.975595
    outer loop
      vertex 82.66667 5.11111 11.01472
      vertex 85.33333 7.66667 10.96631
      vertex 82.66667 7.66667 11.40611
    endloop
  endfacet
  facet normal 0.583006 -0.251331 0.772617
    outer loop
      vertex 85.33333 5.11111 10.42145
      vertex 88.00000 5.11111 8.40922
      vertex 88.00000 7.66667 9.24054
    endloop
  endfacet
  facet normal 0.534813 -0.176192 0.826396
    outer loop
      vertex 85.33333 5.11111 10.42145
      vertex 88.00000 7.66667 9.24054
      vertex 85.33333 7.66667 10.96631
    endloop
  endfacet
  facet normal 0.400710 -0.295488 0.867247
    outer loop
      vertex 88.00000 5.11111 8.40922
      vertex 90.66667 5.11111 7.17709
      vertex 90.66667 7.66667 8.04782
    endloop
  endfacet
  facet normal 0.391399 -0.284664 0.875085
    outer loop
      vertex 88.00000 5.11111 8.40922
      vertex 90.66667 7.66667 8.04782
      vertex 88.00000 7.66667 9.24054
    endloop
  endfacet
  facet normal -0.120768 -0.035527 0.992045
    outer loop
      vertex 90.66667 5.11111 7.17709
      vertex 93.33333 5.11111 7.50172
      vertex 93.33333 7.66667 7.59324
    endloop
  endfacet
  facet normal 0.159298 -0.318395 0.934478
    outer loop
      vertex 90.66667 5.11111 7.17709
      vertex 93.33333 7.66667 7.59324
      vertex 90.66667 7.66667 8.04782
    endloop
  endfacet
  facet normal -0.327920 0.227953 0.916791
    outer loop
      vertex 93.33333 5.11111 7.50172
      vertex 96.00000 5.11111 8.45554
      vertex 96.00000 7.66667 7.82012
    endloop
  endfacet
  facet normal -0.084720 -0.035661 0.995766
    outer loop
      vertex 93.33333 5.11111 7.50172
      vertex 96.00000 7.66667 7.82012
      vertex 93.33333 7.66667 7.59324
    endloop
  endfacet
  facet normal -0.125552 0.310525 0.942237
    outer loop
      vertex 0.00000 7.66667 7.82012
      vertex 2.66667 7.66667 8.17545
      vertex 2.66667 10.22222 7.33324
    endloop
  endfacet
  facet normal 0.110719 0.073298 0.991145
    outer loop
      vertex 0.00000 7.66667 7.82012
      vertex 2.66667 10.22222 7.33324
      vertex 0.00000 10.22222 7.63113
    endloop
  endfacet
  facet normal -0.496357 0.336861 0.800097
    outer loop
      vertex 2.66667 7.66667 8.17545
      vertex 5.33333 7.66667 9.82977
      vertex 5.33333 10.22222 8.75382
    endloop
  endfacet
  facet normal -0.451457 0.279289 0.847458
    outer loop
      vertex 2.66667 7.66667 8.17545
      vertex 5.33333 10.22222 8.75382
      vertex 2.66667 10.22222 7.33324
    endloop
  endfacet
  facet normal -0.635154 0.281787 0.719149
    outer loop
      vertex 5.33333 7.66667 9.82977
      vertex 8.00000 7.66667 12.18498
      vertex 8.00000 10.22222 11.18363
    endloop
  endfacet
  facet normal -0.643094 0.297152 0.705784
    outer loop
      vertex 5.33333 7.66667 9.82977
      vertex 8.00000 10.22222 11.18363
      vertex 5.33333 10.22222 8.75382
    endloop
  endfacet
  facet normal -0.139259 0.152684 0.978414
    outer loop
      vertex 8.00000 7.66667 12.18498
      vertex 10.66667 7.66667 12.56453
      vertex 10.66667 10.22222 12.16573
    endloop
  endfacet
  facet normal -0.324363 0.345101 0.880735
    outer loop
      vertex 8.00000 7.66667 12.18498
      vertex 10.66667 10.22222 12.16573
      vertex 8.00000 10.22222 11.18363
    endloop
  endfacet
  facet normal 0.191246 -0.054842 0.980009
    outer loop
      vertex 10.66667 7.66667 12.56453
      vertex 13.33333 7.66667 12.04414
      vertex 13.33333 10.22222 12.18715
    endloop
  endfacet
  facet normal -0.007936 0.154182 0.988011
    outer loop
      vertex 10.66667 7.66667 12.56453
      vertex 13.33333 10.22222 12.18715
      vertex 10.66667 10.22222 12.16573
    endloop
  endfacet
  facet normal 0.251323 -0.307306 0.917823
    outer loop
      vertex 13.33333 7.66667 12.04414
      vertex 16.00000 7.66667 11.31394
      vertex 16.00000 10.22222 12.16959
    endloop
  endfacet
  facet normal 0.006575 -0.055872 0.998416
    outer loop
      vertex 13.33333 7.66667 12.04414
      vertex 16.00000 10.22222 12.16959
      vertex 13.33333 10.22222 12.18715
    endloop
  endfacet
  facet normal 0.253769 -0.301643 0.919028
    outer loop
      vertex 16.00000 7.66667 11.31394
      vertex 18.66667 7.66667 10.57760
      vertex 18.66667 10.22222 11.41638
    endloop
  endfacet
  facet normal 0.258720 -0.306687 0.915973
    outer loop
      vertex 16.00000 7.66667 11.31394
      vertex 18.66667 10.22222 11.41638
      vertex 16.00000 10.22222 12.16959
    endloop
  endfacet
  facet normal 0.348286 -0.147364 0.925733
    outer loop
      vertex 18.66667 7.66667 10.57760
      vertex 21.33333 7.66667 9.57433
      vertex 21.33333 10.22222 9.98114
    endloop
  endfacet
  facet normal 0.455298 -0.277653 0.845939
    outer loop
      vertex 18.66667 7.66667 10.57760
      vertex 21.33333 10.22222 9.98114
      vertex 18.66667 10.22222 11.41638
    endloop
  endfacet
  facet normal 0.249947 -0.086037 0.964429
    outer loop
      vertex 21.33333 7.66667 9.57433
      vertex 24.00000 7.66667 8.88322
      vertex 24.00000 10.22222 9.11120
    endloop
  endfacet
  facet normal 0.306649 -0.149634 0.939987
    outer loop
      vertex 21.33333 7.66667 9.57433
      vertex 24.00000 10.22222 9.11120
      vertex 21.33333 10.22222 9.98114
    endloop
  endfacet
  facet normal 0.226783 -0.142837 0.963414
    outer loop
      vertex 24.00000 7.66667 8.88322
      vertex 26.66667 7.66667 8.25550
      vertex 26.66667 10.22222 8.63439
    endloop
  endfacet
  facet normal 0.175337 -0.087480 0.980614
    outer loop
      vertex 24.00000 7.66667 8.88322
      vertex 26.66667 10.22222 8.63439
      vertex 24.00000 10.22222 9.11120
    endloop
  endfacet
  facet normal -0.249973 -0.036570 0.967562
    outer loop
      vertex 26.66667 7.66667 8.25550
      vertex 29.33333 7.66667 8.94444
      vertex 29.33333 10.22222 9.04103
    endloop
  endfacet
  facet normal -0.149154 -0.145018 0.978122
    outer loop
      vertex 26.66667 7.66667 8.25550
      vertex 29.33333 10.22222 9.04103
      vertex 26.66667 10.22222 8.63439
    endloop
  endfacet
  facet normal 0.124294 0.028577 0.991834
    outer loop
      vertex 29.33333 7.66667 8.94444
      vertex 32.00000 7.66667 8.61026
      vertex 32.00000 10.22222 8.53663
    endloop
  endfacet
  facet normal 0.185726 -0.037112 0.981900
    outer loop
      vertex 29.33333 7.66667 8.94444
      vertex 32.00000 10.22222 8.53663
      vertex 29.33333 10.22222 9.04103
    endloop
  endfacet
  facet normal 0.063800 0.023728 0.997681
    outer loop
      vertex 32.00000 7.66667 8.61026
      vertex 34.66667 7.66667 8.43973
      vertex 34.66667 10.22222 8.37895
    endloop
  endfacet
  facet normal 0.059002 0.028750 0.997844
    outer loop
      vertex 32.00000 7.66667 8.61026
      vertex 34.66667 10.22222 8.37895
      vertex 32.00000 10.22222 8.53663
    endloop
  endfacet
  facet normal -0.212847 0.138408 0.967233
    outer loop
      vertex 34.66667 7.66667 8.43973
      vertex 37.33333 7.66667 9.02655
      vertex 37.33333 10.22222 8.66086
    endloop
  endfacet
  facet normal -0.105101 0.023645 0.994180
    outer loop
      vertex 34.66667 7.66667 8.43973
      vertex 37.33333 10.22222 8.66086
      vertex 34.66667 10.22222 8.37895
    endloop
  endfacet
  facet normal -0.576201 0.198901 0.792736
    outer loop
      vertex 37.33333 7.66667 9.02655
      vertex 40.00000 7.66667 10.96482
      vertex 40.00000 10.22222 10.32362
    endloop
  endfacet
  facet normal -0.525246 0.120540 0.842370
    outer loop
      vertex 37.33333 7.66667 9.02655
      vertex 40.00000 10.22222 10.32362
      vertex 37.33333 10.22222 8.66086
    endloop
  endfacet
  facet normal -0.265853 0.317630 0.910183
    outer loop
      vertex 40.00000 7.66667 10.96482
      vertex 42.66667 7.66667 11.74372
      vertex 42.66667 10.22222 10.85190
    endloop
  endfacet
  facet normal -0.188697 0.238990 0.952511
    outer loop
      vertex 40.00000 7.66667 10.96482
      vertex 42.66667 10.22222 10.85190
      vertex 40.00000 10.22222 10.32362
    endloop
  endfacet
  facet normal -0.230999 0.216810 0.948490
    outer loop
      vertex 42.66667 7.66667 11.74372
      vertex 45.33333 7.66667 12.39317
      vertex 45.33333 10.22222 11.80901
    endloop
  endfacet
  facet normal -0.320948 0.312056 0.894211
    outer loop
      vertex 42.66667 7.66667 11.74372
      vertex 45.33333 10.22222 11.80901
      vertex 42.66667 10.22222 10.85190
    endloop
  endfacet
  facet normal -0.000131 -0.063688 0.997970
    outer loop
      vertex 45.33333 7.66667 12.39317
      vertex 48.00000 7.66667 12.39352
      vertex 48.00000 10.22222 12.55661
    endloop
  endfacet
  facet normal -0.263632 0.214954 0.940369
    outer loop
      vertex 45.33333 7.66667 12.39317
      vertex 48.00000 10.22222 12.55661
      vertex 45.33333 10.22222 11.80901
    endloop
  endfacet
  facet normal 0.191150 -0.348715 0.917529
    outer loop
      vertex 48.00000 7.66667 12.39352
      vertex 50.66667 7.66667 11.83797
      vertex 50.66667 10.22222 12.80923
    endloop
  endfacet
  facet normal -0.094120 -0.063406 0.993540
    outer loop
      vertex 48.00000 7.66667 12.39352
      vertex 50.66667 10.22222 12.80923
      vertex 48.00000 10.22222 12.55661
    endloop
  endfacet
  facet normal 0.515558 -0.291155 0.805872
    outer loop
      vertex 50.66667 7.66667 11.83797
      vertex 53.33333 7.66667 10.13197
      vertex 53.33333 10.22222 11.05527
    endloop
  endfacet
  facet normal 0.523754 -0.302640 0.796298
    outer loop
      vertex 50.66667 7.66667 11.83797
      vertex 53.33333 10.22222 11.05527
      vertex 50.66667 10.22222 12.80923
    endloop
  endfacet
  facet normal 0.570505 -0.313975 0.758910
    outer loop
      vertex 53.33333 7.66667 10.13197
      vertex 56.00000 7.66667 8.12732
      vertex 56.00000 10.22222 9.18460
    endloop
  endfacet
  facet normal 0.550703 -0.283627 0.785036
    outer loop
      vertex 53.33333 7.66667 10.13197
      vertex 56.00000 10.22222 9.18460
      vertex 53.33333 10.22222 11.05527
    endloop
  endfacet
  facet normal 0.223092 -0.212761 0.951295
    outer loop
      vertex 56.00000 7.66667 8.12732
      vertex 58.66667 7.66667 7.50195
      vertex 58.66667 10.22222 8.07351
    endloop
  endfacet
  facet normal 0.359299 -0.356765 0.862336
    outer loop
      vertex 56.00000 7.66667 8.12732
      vertex 58.66667 10.22222 8.07351
      vertex 56.00000 10.22222 9.18460
    endloop
  endfacet
  facet normal -0.140089 0.090051 0.986035
    outer loop
      vertex 58.66667 7.66667 7.50195
      vertex 61.33333 7.66667 7.88081
      vertex 61.33333 10.22222 7.64742
    endloop
  endfacet
  facet normal 0.154070 -0.215656 0.964238
    outer loop
      vertex 58.66667 7.66667 7.50195
      vertex 61.33333 10.22222 7.64742
      vertex 58.66667 10.22222 8.07351
    endloop
  endfacet
  facet normal -0.346113 0.306387 0.886754
    outer loop
      vertex 61.33333 7.66667 7.88081
      vertex 64.00000 7.66667 8.92165
      vertex 64.00000 10.22222 8.03867
    endloop
  endfacet
  facet normal -0.144575 0.089993 0.985393
    outer loop
      vertex 61.33333 7.66667 7.88081
      vertex 64.00000 10.22222 8.03867
      vertex 61.33333 10.22222 7.64742
    endloop
  endfacet
  facet normal -0.098542 0.291391 0.951515
    outer loop
      vertex 64.00000 7.66667 8.92165
      vertex 66.66667 7.66667 9.19782
      vertex 66.66667 10.22222 8.41521
    endloop
  endfacet
  facet normal -0.132288 0.323701 0.936866
    outer loop
      vertex 64.00000 7.66667 8.92165
      vertex 66.66667 10.22222 8.41521
      vertex 64.00000 10.22222 8.03867
    endloop
  endfacet
  facet normal -0.409140 0.186154 0.893281
    outer loop
      vertex 66.66667 7.66667 9.19782
      vertex 69.33333 7.66667 10.41920
      vertex 69.33333 10.22222 9.88664
    endloop
  endfacet
  facet normal -0.466637 0.258981 0.845682
    outer loop
      vertex 66.66667 7.66667 9.19782
      vertex 69.33333 10.22222 9.88664
      vertex 66.66667 10.22222 8.41521
    endloop
  endfacet
  facet normal -0.350722 0.104377 0.930645
    outer loop
      vertex 69.33333 7.66667 10.41920
      vertex 72.00000 7.66667 11.42416
      vertex 72.00000 10.22222 11.13754
    endloop
  endfacet
  facet normal -0.417322 0.185397 0.889646
    outer loop
      vertex 69.33333 7.66667 10.41920
      vertex 72.00000 10.22222 11.13754
      vertex 69.33333 10.22222 9.88664
    endloop
  endfacet
  facet normal -0.049872 0.063753 0.996719
    outer loop
      vertex 72.00000 7.66667 11.42416
      vertex 74.66667 7.66667 11.55759
      vertex 74.66667 10.22222 11.39413
    endloop
  endfacet
  facet normal -0.095187 0.110951 0.989257
    outer loop
      vertex 72.00000 7.66667 11.42416
      vertex 74.66667 10.22222 11.39413
      vertex 72.00000 10.22222 11.13754
    endloop
  endfacet
  facet normal 0.266619 0.061443 0.961841
    outer loop
      vertex 74.66667 7.66667 11.55759
      vertex 77.33333 7.66667 10.81840
      vertex 77.33333 10.22222 10.65515
    endloop
  endfacet
  facet normal 0.266548 0.061523 0.961856
    outer loop
      vertex 74.66667 7.66667 11.55759
      vertex 77.33333 10.22222 10.65515
      vertex 74.66667 10.22222 11.39413
    endloop
  endfacet
  facet normal -0.232173 -0.028697 0.972251
    outer loop
      vertex 77.33333 7.66667 10.81840
      vertex 80.00000 7.66667 11.45520
      vertex 80.00000 10.22222 11.53063
    endloop
  endfacet
  facet normal -0.311352 0.060582 0.948362
    outer loop
      vertex 77.33333 7.66667 10.81840
      vertex 80.00000 10.22222 11.53063
      vertex 77.33333 10.22222 10.65515
    endloop
  endfacet
  facet normal 0.018365 -0.066158 0.997640
    outer loop
      vertex 80.00000 7.66667 11.45520
      vertex 82.66667 7.66667 11.40611
      vertex 82.66667 10.22222 11.57558
    endloop
  endfacet
  facet normal -0.016847 -0.029499 0.999423
    outer loop
      vertex 80.00000 7.66667 11.45520
      vertex 82.66667 10.22222 11.57558
      vertex 80.00000 10.22222 11.53063
    endloop
  endfacet
  facet normal 0.162130 -0.085567 0.983052
    outer loop
      vertex 82.66667 7.66667 11.40611
      vertex 85.33333 7.66667 10.96631
      vertex 85.33333 10.22222 11.18875
    endloop
  endfacet
  facet normal 0.143251 -0.065487 0.987517
    outer loop
      vertex 82.66667 7.66667 11.40611
      vertex 85.33333 10.22222 11.18875
      vertex 82.66667 10.22222 11.57558
    endloop
  endfacet
  facet normal 0.529814 -0.221523 0.818672
    outer loop
      vertex 85.33333 7.66667 10.96631
      vertex 88.00000 7.66667 9.24054
      vertex 88.00000 10.22222 9.93204
    endloop
  endfacet
  facet normal 0.424983 -0.078494 0.901791
    outer loop
      vertex 85.33333 7.66667 10.96631
      vertex 88.00000 10.22222 9.93204
      vertex 85.33333 10.22222 11.18875
    endloop
  endfacet
  facet normal 0.377954 -0.378262 0.845026
    outer loop
      vertex 88.00000 7.66667 9.24054
      vertex 90.66667 7.66667 8.04782
      vertex 90.66667 10.22222 9.19177
    endloop
  endfacet
  facet normal 0.258833 -0.252293 0.932391
    outer loop
      vertex 88.00000 7.66667 9.24054
      vertex 90.66667 10.22222 9.19177
      vertex 88.00000 10.22222 9.93204
    endloop
  endfacet
  facet normal 0.164164 -0.213646 0.963019
    outer loop
      vertex 90.66667 7.66667 8.04782
      vertex 93.33333 7.66667 7.59324
      vertex 93.33333 10.22222 8.16019
    endloop
  endfacet
  facet normal 0.332939 -0.385258 0.860655
    outer loop
      vertex 90.66667 7.66667 8.04782
      vertex 93.33333 10.22222 8.16019
      vertex 90.66667 10.22222 9.19177
    endloop
  endfacet
  facet normal -0.084544 0.073487 0.993706
    outer loop
      vertex 93.33333 7.66667 7.59324
      vertex 96.00000 7.66667 7.82012
      vertex 96.00000 10.22222 7.63113
    endloop
  endfacet
  facet normal 0.190154 -0.212633 0.958451
    outer loop
      vertex 93.33333 7.66667 7.59324
      vertex 96.00000 10.22222 7.63113
      vertex 93.33333 10.22222 8.16019
    endloop
  endfacet
  facet normal 0.110178 0.122791 0.986298
    outer loop
      vertex 0.00000 10.22222 7.63113
      vertex 2.66667 10.22222 7.33324
      vertex 2.66667 12.77778 7.01508
    endloop
  endfacet
  facet normal 0.305159 -0.089887 0.948050
    outer loop
      vertex 0.00000 10.22222 7.63113
      vertex 2.66667 12.77778 7.01508
      vertex 0.00000 12.77778 7.87343
    endloop
  endfacet
  facet normal -0.454597 0.255205 0.853353
    outer loop
      vertex 2.66667 10.22222 7.33324
      vertex 5.33333 10.22222 8.75382
      vertex 5.33333 12.77778 7.98955
    endloop
  endfacet
  facet normal -0.340905 0.116143 0.932896
    outer loop
      vertex 2.66667 10.22222 7.33324
      vertex 5.33333 12.77778 7.98955
      vertex 2.66667 12.77778 7.01508
    endloop
  endfacet
  facet normal -0.633695 0.338754 0.695468
    outer loop
      vertex 5.33333 10.22222 8.75382
      vertex 8.00000 10.22222 11.18363
      vertex 8.00000 12.77778 9.93885
    endloop
  endfacet
  facet normal -0.573649 0.234691 0.784759
    outer loop
      vertex 5.33333 10.22222 8.75382
      vertex 8.00000 12.77778 9.93885
      vertex 5.33333 12.77778 7.98955
    endloop
  endfacet
  facet normal -0.330391 0.293346 0.897101
    outer loop
      vertex 8.00000 10.22222 11.18363
      vertex 10.66667 10.22222 12.16573
      vertex 10.66667 12.77778 11.33008
    endloop
  endfacet
  facet normal -0.424641 0.396460 0.813941
    outer loop
      vertex 8.00000 10.22222 11.18363
      vertex 10.66667 12.77778 11.33008
      vertex 8.00000 12.77778 9.93885
    endloop
  endfacet
  facet normal -0.007980 0.114336 0.993410
    outer loop
      vertex 10.66667 10.22222 12.16573
      vertex 13.33333 10.22222 12.18715
      vertex 13.33333 12.77778 11.89302
    endloop
  endfacet
  facet normal -0.196727 0.304725 0.931902
    outer loop
      vertex 10.66667 10.22222 12.16573
      vertex 13.33333 12.77778 11.89302
      vertex 10.66667 12.77778 11.33008
    endloop
  endfacet
  facet normal 0.006450 -0.201268 0.979515
    outer loop
      vertex 13.33333 10.22222 12.18715
      vertex 16.00000 10.22222 12.16959
      vertex 16.00000 12.77778 12.69470
    endloop
  endfacet
  facet normal -0.286168 0.109558 0.951895
    outer loop
      vertex 13.33333 10.22222 12.18715
      vertex 16.00000 12.77778 12.69470
      vertex 13.33333 12.77778 11.89302
    endloop
  endfacet
  facet normal 0.258638 -0.307617 0.915685
    outer loop
      vertex 16.00000 10.22222 12.16959
      vertex 18.66667 10.22222 11.41638
      vertex 18.66667 12.77778 12.27490
    endloop
  endfacet
  facet normal 0.152402 -0.198921 0.968093
    outer loop
      vertex 16.00000 10.22222 12.16959
      vertex 18.66667 12.77778 12.27490
      vertex 16.00000 12.77778 12.69470
    endloop
  endfacet
  facet normal 0.463603 -0.207647 0.861368
    outer loop
      vertex 18.66667 10.22222 11.41638
      vertex 21.33333 10.22222 9.98114
      vertex 21.33333 12.77778 10.59720
    endloop
  endfacet
  facet normal 0.512211 -0.273506 0.814146
    outer loop
      vertex 18.66667 10.22222 11.41638
      vertex 21.33333 12.77778 10.59720
      vertex 18.66667 12.77778 12.27490
    endloop
  endfacet
  facet normal 0.306716 -0.148201 0.940192
    outer loop
      vertex 21.33333 10.22222 9.98114
      vertex 24.00000 10.22222 9.11120
      vertex 24.00000 12.77778 9.51403
    endloop
  endfacet
  facet normal 0.367279 -0.217974 0.904209
    outer loop
      vertex 21.33333 10.22222 9.98114
      vertex 24.00000 12.77778 9.51403
      vertex 21.33333 12.77778 10.59720
    endloop
  endfacet
  facet normal 0.173555 -0.166501 0.970647
    outer loop
      vertex 24.00000 10.22222 9.11120
      vertex 26.66667 10.22222 8.63439
      vertex 26.66667 12.77778 9.07276
    endloop
  endfacet
  facet normal 0.161317 -0.153667 0.974866
    outer loop
      vertex 24.00000 10.22222 9.11120
      vertex 26.66667 12.77778 9.07276
      vertex 24.00000 12.77778 9.51403
    endloop
  endfacet
  facet normal -0.150742 -0.008742 0.988534
    outer loop
      vertex 26.66667 10.22222 8.63439
      vertex 29.33333 10.22222 9.04103
      vertex 29.33333 12.77778 9.06363
    endloop
  endfacet
  facet normal 0.003374 -0.169066 0.985599
    outer loop
      vertex 26.66667 10.22222 8.63439
      vertex 29.33333 12.77778 9.06363
      vertex 26.66667 12.77778 9.07276
    endloop
  endfacet
  facet normal 0.185680 0.043318 0.981655
    outer loop
      vertex 29.33333 10.22222 9.04103
      vertex 32.00000 10.22222 8.53663
      vertex 32.00000 12.77778 8.42386
    endloop
  endfacet
  facet normal 0.233285 -0.008599 0.972370
    outer loop
      vertex 29.33333 10.22222 9.04103
      vertex 32.00000 12.77778 8.42386
      vertex 29.33333 12.77778 9.06363
    endloop
  endfacet
  facet normal 0.059009 -0.024434 0.997958
    outer loop
      vertex 32.00000 10.22222 8.53663
      vertex 34.66667 10.22222 8.37895
      vertex 34.66667 12.77778 8.44152
    endloop
  endfacet
  facet normal -0.006616 0.044083 0.999006
    outer loop
      vertex 32.00000 10.22222 8.53663
      vertex 34.66667 12.77778 8.44152
      vertex 32.00000 12.77778 8.42386
    endloop
  endfacet
  facet normal -0.105073 0.033113 0.993913
    outer loop
      vertex 34.66667 10.22222 8.37895
      vertex 37.33333 10.22222 8.66086
      vertex 37.33333 12.77778 8.57572
    endloop
  endfacet
  facet normal -0.050246 -0.024446 0.998438
    outer loop
      vertex 34.66667 10.22222 8.37895
      vertex 37.33333 12.77778 8.57572
      vertex 34.66667 12.77778 8.44152
    endloop
  endfacet
  facet normal -0.519411 0.190540 0.833011
    outer loop
      vertex 37.33333 10.22222 8.66086
      vertex 40.00000 10.22222 10.32362
      vertex 40.00000 12.77778 9.73907
    endloop
  endfacet
  facet normal -0.399675 0.030522 0.916149
    outer loop
      vertex 37.33333 10.22222 8.66086
      vertex 40.00000 12.77778 9.73907
      vertex 37.33333 12.77778 8.57572
    endloop
  endfacet
  facet normal -0.183775 0.325065 0.927664
    outer loop
      vertex 40.00000 10.22222 10.32362
      vertex 42.66667 10.22222 10.85190
      vertex 42.66667 12.77778 9.95640
    endloop
  endfacet
  facet normal -0.079197 0.222277 0.971762
    outer loop
      vertex 40.00000 10.22222 10.32362
      vertex 42.66667 12.77778 9.95640
      vertex 40.00000 12.77778 9.73907
    endloop
  endfacet
  facet normal -0.323198 0.290997 0.900480
    outer loop
      vertex 42.66667 10.22222 10.85190
      vertex 45.33333 10.22222 11.80901
      vertex 45.33333 12.77778 10.98316
    endloop
  endfacet
  facet normal -0.341524 0.310813 0.886993
    outer loop
      vertex 42.66667 10.22222 10.85190
      vertex 45.33333 12.77778 10.98316
      vertex 42.66667 12.77778 9.95640
    endloop
  endfacet
  facet normal -0.267858 0.124016 0.955443
    outer loop
      vertex 45.33333 10.22222 11.80901
      vertex 48.00000 10.22222 12.55661
      vertex 48.00000 12.77778 12.22490
    endloop
  endfacet
  facet normal -0.405104 0.281139 0.869972
    outer loop
      vertex 45.33333 10.22222 11.80901
      vertex 48.00000 12.77778 12.22490
      vertex 45.33333 12.77778 10.98316
    endloop
  endfacet
  facet normal -0.093075 -0.161330 0.982502
    outer loop
      vertex 48.00000 10.22222 12.55661
      vertex 50.66667 10.22222 12.80923
      vertex 50.66667 12.77778 13.22886
    endloop
  endfacet
  facet normal -0.349770 0.120589 0.929042
    outer loop
      vertex 48.00000 10.22222 12.55661
      vertex 50.66667 12.77778 13.22886
      vertex 48.00000 12.77778 12.22490
    endloop
  endfacet
  facet normal 0.536352 -0.217638 0.815451
    outer loop
      vertex 50.66667 10.22222 12.80923
      vertex 53.33333 10.22222 11.05527
      vertex 53.33333 12.77778 11.73733
    endloop
  endfacet
  facet normal 0.483218 -0.141860 0.863931
    outer loop
      vertex 50.66667 10.22222 12.80923
      vertex 53.33333 12.77778 11.73733
      vertex 50.66667 12.77778 13.22886
    endloop
  endfacet
  facet normal 0.537764 -0.350923 0.766592
    outer loop
      vertex 53.33333 10.22222 11.05527
      vertex 56.00000 10.22222 9.18460
      vertex 56.00000 12.77778 10.35446
    endloop
  endfacet
  facet normal 0.447956 -0.230547 0.863819
    outer loop
      vertex 53.33333 10.22222 11.05527
      vertex 56.00000 12.77778 10.35446
      vertex 53.33333 12.77778 11.73733
    endloop
  endfacet
  facet normal 0.363598 -0.326000 0.872652
    outer loop
      vertex 56.00000 10.22222 9.18460
      vertex 58.66667 10.22222 8.07351
      vertex 58.66667 12.77778 9.02820
    endloop
  endfacet
  facet normal 0.412044 -0.379255 0.828484
    outer loop
      vertex 56.00000 10.22222 9.18460
      vertex 58.66667 12.77778 9.02820
      vertex 56.00000 12.77778 10.35446
    endloop
  endfacet
  facet normal 0.156870 -0.107383 0.981764
    outer loop
      vertex 58.66667 10.22222 8.07351
      vertex 61.33333 10.22222 7.64742
      vertex 61.33333 12.77778 7.92694
    endloop
  endfacet
  facet normal 0.360802 -0.326380 0.873669
    outer loop
      vertex 58.66667 10.22222 8.07351
      vertex 61.33333 12.77778 7.92694
      vertex 58.66667 12.77778 9.02820
    endloop
  endfacet
  facet normal -0.140506 0.251294 0.957658
    outer loop
      vertex 61.33333 10.22222 7.64742
      vertex 64.00000 10.22222 8.03867
      vertex 64.00000 12.77778 7.36808
    endloop
  endfacet
  facet normal 0.203951 -0.106443 0.973177
    outer loop
      vertex 61.33333 10.22222 7.64742
      vertex 64.00000 12.77778 7.36808
      vertex 61.33333 12.77778 7.92694
    endloop
  endfacet
  facet normal -0.134481 0.273583 0.952401
    outer loop
      vertex 64.00000 10.22222 8.03867
      vertex 66.66667 10.22222 8.41521
      vertex 66.66667 12.77778 7.68111
    endloop
  endfacet
  facet normal -0.112817 0.252191 0.961079
    outer loop
      vertex 64.00000 10.22222 8.03867
      vertex 66.66667 12.77778 7.68111
      vertex 64.00000 12.77778 7.36808
    endloop
  endfacet
  facet normal -0.470175 0.229938 0.852094
    outer loop
      vertex 66.66667 10.22222 8.41521
      vertex 69.33333 10.22222 9.88664
      vertex 69.33333 12.77778 9.19702
    endloop
  endfacet
  facet normal -0.479473 0.242285 0.843448
    outer loop
      vertex 66.66667 10.22222 8.41521
      vertex 69.33333 12.77778 9.19702
      vertex 66.66667 12.77778 7.68111
    endloop
  endfacet
  facet normal -0.415769 0.203823 0.886337
    outer loop
      vertex 69.33333 10.22222 9.88664
      vertex 72.00000 10.22222 11.13754
      vertex 72.00000 12.77778 10.54986
    endloop
  endfacet
  facet normal -0.439866 0.233974 0.867049
    outer loop
      vertex 69.33333 10.22222 9.88664
      vertex 72.00000 12.77778 10.54986
      vertex 69.33333 12.77778 9.19702
    endloop
  endfacet
  facet normal -0.095226 0.107297 0.989656
    outer loop
      vertex 72.00000 10.22222 11.13754
      vertex 74.66667 10.22222 11.39413
      vertex 74.66667 12.77778 11.11706
    endloop
  endfacet
  facet normal -0.202974 0.219447 0.954277
    outer loop
      vertex 72.00000 10.22222 11.13754
      vertex 74.66667 12.77778 11.11706
      vertex 72.00000 12.77778 10.54986
    endloop
  endfacet
  facet normal 0.267048 -0.006467 0.963661
    outer loop
      vertex 74.66667 10.22222 11.39413
      vertex 77.33333 10.22222 10.65515
      vertex 77.33333 12.77778 10.67230
    endloop
  endfacet
  facet normal 0.163580 0.106335 0.980783
    outer loop
      vertex 74.66667 10.22222 11.39413
      vertex 77.33333 12.77778 10.67230
      vertex 74.66667 12.77778 11.11706
    endloop
  endfacet
  facet normal -0.311848 -0.022164 0.949874
    outer loop
      vertex 77.33333 10.22222 10.65515
      vertex 80.00000 10.22222 11.53063
      vertex 80.00000 12.77778 11.59026
    endloop
  endfacet
  facet normal -0.325483 -0.006345 0.945527
    outer loop
      vertex 77.33333 10.22222 10.65515
      vertex 80.00000 12.77778 11.59026
      vertex 77.33333 12.77778 10.67230
    endloop
  endfacet
  facet normal -0.016847 -0.028811 0.999443
    outer loop
      vertex 80.00000 10.22222 11.53063
      vertex 82.66667 10.22222 11.57558
      vertex 82.66667 12.77778 11.64925
    endloop
  endfacet
  facet normal -0.022110 -0.023321 0.999484
    outer loop
      vertex 80.00000 10.22222 11.53063
      vertex 82.66667 12.77778 11.64925
      vertex 80.00000 12.77778 11.59026
    endloop
  endfacet
  facet normal 0.143558 -0.003261 0.989636
    outer loop
      vertex 82.66667 10.22222 11.57558
      vertex 85.33333 10.22222 11.18875
      vertex 85.33333 12.77778 11.19717
    endloop
  endfacet
  facet normal 0.167078 -0.028410 0.985534
    outer loop
      vertex 82.66667 10.22222 11.57558
      vertex 85.33333 12.77778 11.19717
      vertex 82.66667 12.77778 11.64925
    endloop
  endfacet
  facet normal 0.420703 -0.161494 0.892709
    outer loop
      vertex 85.33333 10.22222 11.18875
      vertex 88.00000 10.22222 9.93204
      vertex 88.00000 12.77778 10.39435
    endloop
  endfacet
  facet normal 0.288275 -0.003155 0.957542
    outer loop
      vertex 85.33333 10.22222 11.18875
      vertex 88.00000 12.77778 10.39435
      vertex 85.33333 12.77778 11.19717
    endloop
  endfacet
  facet normal 0.244682 -0.404027 0.881415
    outer loop
      vertex 88.00000 10.22222 9.93204
      vertex 90.66667 10.22222 9.19177
      vertex 90.66667 12.77778 10.36320
    endloop
  endfacet
  facet normal 0.011494 -0.178002 0.983963
    outer loop
      vertex 88.00000 10.22222 9.93204
      vertex 90.66667 12.77778 10.36320
      vertex 88.00000 12.77778 10.39435
    endloop
  endfacet
  facet normal 0.344364 -0.298286 0.890190
    outer loop
      vertex 90.66667 10.22222 9.19177
      vertex 93.33333 10.22222 8.16019
      vertex 93.33333 12.77778 9.01651
    endloop
  endfacet
  facet normal 0.417214 -0.378694 0.826150
    outer loop
      vertex 90.66667 10.22222 9.19177
      vertex 93.33333 12.77778 9.01651
      vertex 90.66667 12.77778 10.36320
    endloop
  endfacet
  facet normal 0.193768 -0.092601 0.976667
    outer loop
      vertex 93.33333 10.22222 8.16019
      vertex 96.00000 10.22222 7.63113
      vertex 96.00000 12.77778 7.87343
    endloop
  endfacet
  facet normal 0.376531 -0.294336 0.878402
    outer loop
      vertex 93.33333 10.22222 8.16019
      vertex 96.00000 12.77778 7.87343
      vertex 93.33333 12.77778 9.01651
    endloop
  endfacet
  facet normal 0.305407 -0.080419 0.948820
    outer loop
      vertex 0.00000 12.77778 7.87343
      vertex 2.66667 12.77778 7.01508
      vertex 2.66667 15.33333 7.23168
    endloop
  endfacet
  facet normal 0.404600 -0.197992 0.892803
    outer loop
      vertex 0.00000 12.77778 7.87343
      vertex 2.66667 15.33333 7.23168
      vertex 0.00000 15.33333 8.44016
    endloop
  endfacet
  facet normal -0.341293 0.106050 0.933955
    outer loop
      vertex 2.66667 12.77778 7.01508
      vertex 5.33333 12.77778 7.98955
      vertex 5.33333 15.33333 7.69937
    endloop
  endfacet
  facet normal -0.172149 -0.083193 0.981552
    outer loop
      vertex 2.66667 12.77778 7.01508
      vertex 5.33333 15.33333 7.69937
      vertex 2.66667 15.33333 7.23168
    endloop
  endfacet
  facet normal -0.548471 0.369059 0.750317
    outer loop
      vertex 5.33333 12.77778 7.98955
      vertex 8.00000 12.77778 9.93885
      vertex 8.00000 15.33333 8.68185
    endloop
  endfacet
  facet normal -0.343767 0.105948 0.933059
    outer loop
      vertex 5.33333 12.77778 7.98955
      vertex 8.00000 15.33333 8.68185
      vertex 5.33333 15.33333 7.69937
    endloop
  endfacet
  facet normal -0.427526 0.381695 0.819470
    outer loop
      vertex 8.00000 12.77778 9.93885
      vertex 10.66667 12.77778 11.33008
      vertex 10.66667 15.33333 10.13975
    endloop
  endfacet
  facet normal -0.440434 0.396254 0.805606
    outer loop
      vertex 8.00000 12.77778 9.93885
      vertex 10.66667 15.33333 10.13975
      vertex 8.00000 15.33333 8.68185
    endloop
  endfacet
  facet normal -0.198102 0.283090 0.938411
    outer loop
      vertex 10.66667 12.77778 11.33008
      vertex 13.33333 12.77778 11.89302
      vertex 13.33333 15.33333 11.12209
    endloop
  endfacet
  facet normal -0.316738 0.400488 0.859818
    outer loop
      vertex 10.66667 12.77778 11.33008
      vertex 13.33333 15.33333 11.12209
      vertex 10.66667 15.33333 10.13975
    endloop
  endfacet
  facet normal -0.287867 -0.015464 0.957546
    outer loop
      vertex 13.33333 12.77778 11.89302
      vertex 16.00000 12.77778 12.69470
      vertex 16.00000 15.33333 12.73597
    endloop
  endfacet
  facet normal -0.501338 0.249896 0.828379
    outer loop
      vertex 13.33333 12.77778 11.89302
      vertex 16.00000 15.33333 12.73597
      vertex 13.33333 15.33333 11.12209
    endloop
  endfacet
  facet normal 0.151487 -0.225980 0.962281
    outer loop
      vertex 16.00000 12.77778 12.69470
      vertex 18.66667 12.77778 12.27490
      vertex 18.66667 15.33333 12.87504
    endloop
  endfacet
  facet normal -0.052074 -0.016125 0.998513
    outer loop
      vertex 16.00000 12.77778 12.69470
      vertex 18.66667 15.33333 12.87504
      vertex 16.00000 15.33333 12.73597
    endloop
  endfacet
  facet normal 0.517649 -0.234639 0.822790
    outer loop
      vertex 18.66667 12.77778 12.27490
      vertex 21.33333 12.77778 10.59720
      vertex 21.33333 15.33333 11.32598
    endloop
  endfacet
  facet normal 0.492253 -0.199001 0.847399
    outer loop
      vertex 18.66667 12.77778 12.27490
      vertex 21.33333 15.33333 11.32598
      vertex 18.66667 15.33333 12.87504
    endloop
  endfacet
  facet normal 0.367882 -0.210668 0.905694
    outer loop
      vertex 21.33333 12.77778 10.59720
      vertex 24.00000 12.77778 9.51403
      vertex 24.00000 15.33333 10.10846
    endloop
  endfacet
  facet normal 0.402021 -0.251104 0.880526
    outer loop
      vertex 21.33333 12.77778 10.59720
      vertex 24.00000 15.33333 10.10846
      vertex 21.33333 15.33333 11.32598
    endloop
  endfacet
  facet normal 0.160331 -0.188447 0.968907
    outer loop
      vertex 24.00000 12.77778 9.51403
      vertex 26.66667 12.77778 9.07276
      vertex 26.66667 15.33333 9.56980
    endloop
  endfacet
  facet normal 0.193044 -0.222294 0.955677
    outer loop
      vertex 24.00000 12.77778 9.51403
      vertex 26.66667 15.33333 9.56980
      vertex 24.00000 15.33333 10.10846
    endloop
  endfacet
  facet normal 0.003423 -0.015443 0.999875
    outer loop
      vertex 26.66667 12.77778 9.07276
      vertex 29.33333 12.77778 9.06363
      vertex 29.33333 15.33333 9.10310
    endloop
  endfacet
  facet normal 0.169313 -0.188160 0.967434
    outer loop
      vertex 26.66667 12.77778 9.07276
      vertex 29.33333 15.33333 9.10310
      vertex 26.66667 15.33333 9.56980
    endloop
  endfacet
  facet normal 0.232913 0.057067 0.970822
    outer loop
      vertex 29.33333 12.77778 9.06363
      vertex 32.00000 12.77778 8.42386
      vertex 32.00000 15.33333 8.27364
    endloop
  endfacet
  facet normal 0.296979 -0.014746 0.954770
    outer loop
      vertex 29.33333 12.77778 9.06363
      vertex 32.00000 15.33333 8.27364
      vertex 29.33333 15.33333 9.10310
    endloop
  endfacet
  facet normal -0.006621 -0.022807 0.999718
    outer loop
      vertex 32.00000 12.77778 8.42386
      vertex 34.66667 12.77778 8.44152
      vertex 34.66667 15.33333 8.49982
    endloop
  endfacet
  facet normal -0.084369 0.058471 0.994718
    outer loop
      vertex 32.00000 12.77778 8.42386
      vertex 34.66667 15.33333 8.49982
      vertex 32.00000 15.33333 8.27364
    endloop
  endfacet
  facet normal -0.050223 -0.038911 0.997980
    outer loop
      vertex 34.66667 12.77778 8.44152
      vertex 37.33333 12.77778 8.57572
      vertex 37.33333 15.33333 8.67536
    endloop
  endfacet
  facet normal -0.065668 -0.022758 0.997582
    outer loop
      vertex 34.66667 12.77778 8.44152
      vertex 37.33333 15.33333 8.67536
      vertex 34.66667 15.33333 8.49982
    endloop
  endfacet
  facet normal -0.394323 0.165857 0.903881
    outer loop
      vertex 37.33333 12.77778 8.57572
      vertex 40.00000 12.77778 9.73907
      vertex 40.00000 15.33333 9.27014
    endloop
  endfacet
  facet normal -0.217536 -0.038027 0.975311
    outer loop
      vertex 37.33333 12.77778 8.57572
      vertex 40.00000 15.33333 9.27014
      vertex 37.33333 15.33333 8.67536
    endloop
  endfacet
  facet normal -0.077957 0.280993 0.956538
    outer loop
      vertex 40.00000 12.77778 9.73907
      vertex 42.66667 12.77778 9.95640
      vertex 42.66667 15.33333 9.20568
    endloop
  endfacet
  facet normal 0.023769 0.180430 0.983301
    outer loop
      vertex 40.00000 12.77778 9.73907
      vertex 42.66667 15.33333 9.20568
      vertex 40.00000 15.33333 9.27014
    endloop
  endfacet
  facet normal -0.345045 0.279075 0.896137
    outer loop
      vertex 42.66667 12.77778 9.95640
      vertex 45.33333 12.77778 10.98316
      vertex 45.33333 15.33333 10.18731
    endloop
  endfacet
  facet normal -0.333027 0.265762 0.904690
    outer loop
      vertex 42.66667 12.77778 9.95640
      vertex 45.33333 15.33333 10.18731
      vertex 42.66667 15.33333 9.20568
    endloop
  endfacet
  facet normal -0.410780 0.230331 0.882161
    outer loop
      vertex 45.33333 12.77778 10.98316
      vertex 48.00000 12.77778 12.22490
      vertex 48.00000 15.33333 11.55765
    endloop
  endfacet
  facet normal -0.440475 0.266937 0.857161
    outer loop
      vertex 45.33333 12.77778 10.98316
      vertex 48.00000 15.33333 11.55765
      vertex 45.33333 15.33333 10.18731
    endloop
  endfacet
  facet normal -0.351357 0.074674 0.933259
    outer loop
      vertex 48.00000 12.77778 12.22490
      vertex 50.66667 12.77778 13.22886
      vertex 50.66667 15.33333 13.02438
    endloop
  endfacet
  facet normal -0.469797 0.223015 0.854140
    outer loop
      vertex 48.00000 12.77778 12.22490
      vertex 50.66667 15.33333 13.02438
      vertex 48.00000 15.33333 11.55765
    endloop
  endfacet
  facet normal 0.485070 -0.112239 0.867242
    outer loop
      vertex 50.66667 12.77778 13.22886
      vertex 53.33333 12.77778 11.73733
      vertex 53.33333 15.33333 12.06807
    endloop
  endfacet
  facet normal 0.336613 0.075105 0.938643
    outer loop
      vertex 50.66667 12.77778 13.22886
      vertex 53.33333 15.33333 12.06807
      vertex 50.66667 15.33333 13.02438
    endloop
  endfacet
  facet normal 0.432234 -0.344161 0.833503
    outer loop
      vertex 53.33333 12.77778 11.73733
      vertex 56.00000 12.77778 10.35446
      vertex 56.00000 15.33333 11.40967
    endloop
  endfacet
  facet normal 0.237832 -0.124667 0.963273
    outer loop
      vertex 53.33333 12.77778 11.73733
      vertex 56.00000 15.33333 11.40967
      vertex 53.33333 15.33333 12.06807
    endloop
  endfacet
  facet normal 0.410129 -0.389579 0.824634
    outer loop
      vertex 56.00000 12.77778 10.35446
      vertex 58.66667 12.77778 9.02820
      vertex 58.66667 15.33333 10.23551
    endloop
  endfacet
  facet normal 0.376958 -0.353500 0.856120
    outer loop
      vertex 56.00000 12.77778 10.35446
      vertex 58.66667 15.33333 10.23551
      vertex 56.00000 15.33333 11.40967
    endloop
  endfacet
  facet normal 0.365972 -0.284140 0.886188
    outer loop
      vertex 58.66667 12.77778 9.02820
      vertex 61.33333 12.77778 7.92694
      vertex 61.33333 15.33333 8.74633
    endloop
  endfacet
  facet normal 0.450732 -0.381306 0.807122
    outer loop
      vertex 58.66667 12.77778 9.02820
      vertex 61.33333 15.33333 8.74633
      vertex 58.66667 15.33333 10.23551
    endloop
  endfacet
  facet normal 0.204238 0.092442 0.974547
    outer loop
      vertex 61.33333 12.77778 7.92694
      vertex 64.00000 12.77778 7.36808
      vertex 64.00000 15.33333 7.12567
    endloop
  endfacet
  facet normal 0.500893 -0.264258 0.824181
    outer loop
      vertex 61.33333 12.77778 7.92694
      vertex 64.00000 15.33333 7.12567
      vertex 61.33333 15.33333 8.74633
    endloop
  endfacet
  facet normal -0.114504 0.188146 0.975444
    outer loop
      vertex 64.00000 12.77778 7.36808
      vertex 66.66667 12.77778 7.68111
      vertex 66.66667 15.33333 7.18819
    endloop
  endfacet
  facet normal -0.023334 0.094407 0.995260
    outer loop
      vertex 64.00000 12.77778 7.36808
      vertex 66.66667 15.33333 7.18819
      vertex 64.00000 15.33333 7.12567
    endloop
  endfacet
  facet normal -0.480676 0.232320 0.845564
    outer loop
      vertex 66.66667 12.77778 7.68111
      vertex 69.33333 12.77778 9.19702
      vertex 69.33333 15.33333 8.49488
    endloop
  endfacet
  facet normal -0.433567 0.170665 0.884813
    outer loop
      vertex 66.66667 12.77778 7.68111
      vertex 69.33333 15.33333 8.49488
      vertex 66.66667 15.33333 7.18819
    endloop
  endfacet
  facet normal -0.434681 0.277304 0.856828
    outer loop
      vertex 69.33333 12.77778 9.19702
      vertex 72.00000 12.77778 10.54986
      vertex 72.00000 15.33333 9.72278
    endloop
  endfacet
  facet normal -0.405805 0.242138 0.881301
    outer loop
      vertex 69.33333 12.77778 9.19702
      vertex 72.00000 15.33333 9.72278
      vertex 69.33333 15.33333 8.49488
    endloop
  endfacet
  facet normal -0.204470 0.184614 0.961306
    outer loop
      vertex 72.00000 12.77778 10.54986
      vertex 74.66667 12.77778 11.11706
      vertex 74.66667 15.33333 10.62628
    endloop
  endfacet
  facet normal -0.306804 0.293066 0.905529
    outer loop
      vertex 72.00000 12.77778 10.54986
      vertex 74.66667 15.33333 10.62628
      vertex 72.00000 15.33333 9.72278
    endloop
  endfacet
  facet normal 0.164366 -0.042226 0.985495
    outer loop
      vertex 74.66667 12.77778 11.11706
      vertex 77.33333 12.77778 10.67230
      vertex 77.33333 15.33333 10.78180
    endloop
  endfacet
  facet normal -0.057180 0.188290 0.980448
    outer loop
      vertex 74.66667 12.77778 11.11706
      vertex 77.33333 15.33333 10.78180
      vertex 74.66667 15.33333 10.62628
    endloop
  endfacet
  facet normal -0.325441 -0.017210 0.945406
    outer loop
      vertex 77.33333 12.77778 10.67230
      vertex 80.00000 12.77778 11.59026
      vertex 80.00000 15.33333 11.63678
    endloop
  endfacet
  facet normal -0.305055 -0.040768 0.951462
    outer loop
      vertex 77.33333 12.77778 10.67230
      vertex 80.00000 15.33333 11.63678
      vertex 77.33333 15.33333 10.78180
    endloop
  endfacet
  facet normal -0.022105 -0.030602 0.999287
    outer loop
      vertex 80.00000 12.77778 11.59026
      vertex 82.66667 12.77778 11.64925
      vertex 82.66667 15.33333 11.72751
    endloop
  endfacet
  facet normal -0.033998 -0.018190 0.999256
    outer loop
      vertex 80.00000 12.77778 11.59026
      vertex 82.66667 15.33333 11.72751
      vertex 80.00000 15.33333 11.63678
    endloop
  endfacet
  facet normal 0.167079 0.028233 0.985539
    outer loop
      vertex 82.66667 12.77778 11.64925
      vertex 85.33333 12.77778 11.19717
      vertex 85.33333 15.33333 11.12396
    endloop
  endfacet
  facet normal 0.220650 -0.029855 0.974896
    outer loop
      vertex 82.66667 12.77778 11.64925
      vertex 85.33333 15.33333 11.12396
      vertex 82.66667 15.33333 11.72751
    endloop
  endfacet
  facet normal 0.287141 -0.088650 0.953777
    outer loop
      vertex 85.33333 12.77778 11.19717
      vertex 88.00000 12.77778 10.39435
      vertex 88.00000 15.33333 10.63188
    endloop
  endfacet
  facet normal 0.181394 0.028161 0.983007
    outer loop
      vertex 85.33333 12.77778 11.19717
      vertex 88.00000 15.33333 10.63188
      vertex 85.33333 15.33333 11.12396
    endloop
  endfacet
  facet normal 0.011002 -0.335892 0.941836
    outer loop
      vertex 88.00000 12.77778 10.39435
      vertex 90.66667 12.77778 10.36320
      vertex 90.66667 15.33333 11.27460
    endloop
  endfacet
  facet normal -0.233359 -0.089993 0.968217
    outer loop
      vertex 88.00000 12.77778 10.39435
      vertex 90.66667 15.33333 11.27460
      vertex 88.00000 15.33333 10.63188
    endloop
  endfacet
  facet normal 0.430868 -0.293984 0.853186
    outer loop
      vertex 90.66667 12.77778 10.36320
      vertex 93.33333 12.77778 9.01651
      vertex 93.33333 15.33333 9.89708
    endloop
  endfacet
  facet normal 0.437516 -0.302056 0.846961
    outer loop
      vertex 90.66667 12.77778 10.36320
      vertex 93.33333 15.33333 9.89708
      vertex 90.66667 15.33333 11.27460
    endloop
  endfacet
  facet normal 0.386046 -0.199721 0.900600
    outer loop
      vertex 93.33333 12.77778 9.01651
      vertex 96.00000 12.77778 7.87343
      vertex 96.00000 15.33333 8.44016
    endloop
  endfacet
  facet normal 0.458931 -0.289441 0.840004
    outer loop
      vertex 93.33333 12.77778 9.01651
      vertex 96.00000 15.33333 8.44016
      vertex 93.33333 15.33333 9.89708
    endloop
  endfacet
  facet normal 0.402487 -0.221837 0.888140
    outer loop
      vertex 0.00000 15.33333 8.44016
      vertex 2.66667 15.33333 7.23168
      vertex 2.66667 17.88889 7.87000
    endloop
  endfacet
  facet normal 0.419077 -0.242061 0.875089
    outer loop
      vertex 0.00000 15.33333 8.44016
      vertex 2.66667 17.88889 7.87000
      vertex 0.00000 17.88889 9.14706
    endloop
  endfacet
  facet normal -0.172158 -0.082529 0.981606
    outer loop
      vertex 2.66667 15.33333 7.23168
      vertex 5.33333 15.33333 7.69937
      vertex 5.33333 17.88889 7.91423
    endloop
  endfacet
  facet normal -0.016090 -0.242301 0.970068
    outer loop
      vertex 2.66667 15.33333 7.23168
      vertex 5.33333 17.88889 7.91423
      vertex 2.66667 17.88889 7.87000
    endloop
  endfacet
  facet normal -0.324504 0.344861 0.880777
    outer loop
      vertex 5.33333 15.33333 7.69937
      vertex 8.00000 15.33333 8.68185
      vertex 8.00000 17.88889 7.68124
    endloop
  endfacet
  facet normal 0.086736 -0.083464 0.992729
    outer loop
      vertex 5.33333 15.33333 7.69937
      vertex 8.00000 17.88889 7.68124
      vertex 5.33333 17.88889 7.91423
    endloop
  endfacet
  facet normal -0.436273 0.415778 0.797994
    outer loop
      vertex 8.00000 15.33333 8.68185
      vertex 10.66667 15.33333 10.13975
      vertex 10.66667 17.88889 8.80823
    endloop
  endfacet
  facet normal -0.366195 0.339266 0.866487
    outer loop
      vertex 8.00000 15.33333 8.68185
      vertex 10.66667 17.88889 8.80823
      vertex 8.00000 17.88889 7.68124
    endloop
  endfacet
  facet normal -0.319603 0.380962 0.867595
    outer loop
      vertex 10.66667 15.33333 10.13975
      vertex 13.33333 15.33333 11.12209
      vertex 13.33333 17.88889 9.99994
    endloop
  endfacet
  facet normal -0.368442 0.429564 0.824454
    outer loop
      vertex 10.66667 15.33333 10.13975
      vertex 13.33333 17.88889 9.99994
      vertex 10.66667 17.88889 8.80823
    endloop
  endfacet
  facet normal -0.511036 0.160702 0.844403
    outer loop
      vertex 13.33333 15.33333 11.12209
      vertex 16.00000 15.33333 12.73597
      vertex 16.00000 17.88889 12.24961
    endloop
  endfacet
  facet normal -0.611304 0.318180 0.724616
    outer loop
      vertex 13.33333 15.33333 11.12209
      vertex 16.00000 17.88889 12.24961
      vertex 13.33333 17.88889 9.99994
    endloop
  endfacet
  facet normal -0.052059 -0.028850 0.998227
    outer loop
      vertex 16.00000 15.33333 12.73597
      vertex 18.66667 15.33333 12.87504
      vertex 18.66667 17.88889 12.94890
    endloop
  endfacet
  facet normal -0.249465 0.181048 0.951309
    outer loop
      vertex 16.00000 15.33333 12.73597
      vertex 18.66667 17.88889 12.94890
      vertex 16.00000 17.88889 12.24961
    endloop
  endfacet
  facet normal 0.489256 -0.226409 0.842240
    outer loop
      vertex 18.66667 15.33333 12.87504
      vertex 21.33333 15.33333 11.32598
      vertex 21.33333 17.88889 12.01296
    endloop
  endfacet
  facet normal 0.331050 -0.027261 0.943219
    outer loop
      vertex 18.66667 15.33333 12.87504
      vertex 21.33333 17.88889 12.01296
      vertex 18.66667 17.88889 12.94890
    endloop
  endfacet
  facet normal 0.400702 -0.263044 0.877636
    outer loop
      vertex 21.33333 15.33333 11.32598
      vertex 24.00000 15.33333 10.10846
      vertex 24.00000 17.88889 10.87441
    endloop
  endfacet
  facet normal 0.381187 -0.240001 0.892802
    outer loop
      vertex 21.33333 15.33333 11.32598
      vertex 24.00000 17.88889 10.87441
      vertex 21.33333 17.88889 12.01296
    endloop
  endfacet
  facet normal 0.192192 -0.240396 0.951458
    outer loop
      vertex 24.00000 15.33333 10.10846
      vertex 26.66667 15.33333 9.56980
      vertex 26.66667 17.88889 10.21549
    endloop
  endfacet
  facet normal 0.230328 -0.279382 0.932145
    outer loop
      vertex 24.00000 15.33333 10.10846
      vertex 26.66667 17.88889 10.21549
      vertex 24.00000 17.88889 10.87441
    endloop
  endfacet
  facet normal 0.171880 -0.077075 0.982098
    outer loop
      vertex 26.66667 15.33333 9.56980
      vertex 29.33333 15.33333 9.10310
      vertex 29.33333 17.88889 9.30366
    endloop
  endfacet
  facet normal 0.314677 -0.232518 0.920279
    outer loop
      vertex 26.66667 15.33333 9.56980
      vertex 29.33333 17.88889 9.30366
      vertex 26.66667 17.88889 10.21549
    endloop
  endfacet
  facet normal 0.296812 0.036574 0.954235
    outer loop
      vertex 29.33333 15.33333 9.10310
      vertex 32.00000 15.33333 8.27364
      vertex 32.00000 17.88889 8.17569
    endloop
  endfacet
  facet normal 0.388557 -0.072092 0.918600
    outer loop
      vertex 29.33333 15.33333 9.10310
      vertex 32.00000 17.88889 8.17569
      vertex 29.33333 17.88889 9.30366
    endloop
  endfacet
  facet normal -0.084513 0.004893 0.996410
    outer loop
      vertex 32.00000 15.33333 8.27364
      vertex 34.66667 15.33333 8.49982
      vertex 34.66667 17.88889 8.48727
    endloop
  endfacet
  facet normal -0.115969 0.038042 0.992524
    outer loop
      vertex 32.00000 15.33333 8.27364
      vertex 34.66667 17.88889 8.48727
      vertex 32.00000 17.88889 8.17569
    endloop
  endfacet
  facet normal -0.065556 -0.062783 0.995872
    outer loop
      vertex 34.66667 15.33333 8.49982
      vertex 37.33333 15.33333 8.67536
      vertex 37.33333 17.88889 8.83647
    endloop
  endfacet
  facet normal -0.129840 0.004869 0.991523
    outer loop
      vertex 34.66667 15.33333 8.49982
      vertex 37.33333 17.88889 8.83647
      vertex 34.66667 17.88889 8.48727
    endloop
  endfacet
  facet normal -0.216273 0.114033 0.969651
    outer loop
      vertex 37.33333 15.33333 8.67536
      vertex 40.00000 15.33333 9.27014
      vertex 40.00000 17.88889 8.96960
    endloop
  endfacet
  facet normal -0.049763 -0.062840 0.996782
    outer loop
      vertex 37.33333 15.33333 8.67536
      vertex 40.00000 17.88889 8.96960
      vertex 37.33333 17.88889 8.83647
    endloop
  endfacet
  facet normal 0.023733 0.188289 0.981827
    outer loop
      vertex 40.00000 15.33333 9.27014
      vertex 42.66667 15.33333 9.20568
      vertex 42.66667 17.88889 8.71559
    endloop
  endfacet
  facet normal 0.094181 0.116278 0.988741
    outer loop
      vertex 40.00000 15.33333 9.27014
      vertex 42.66667 17.88889 8.71559
      vertex 40.00000 17.88889 8.96960
    endloop
  endfacet
  facet normal -0.338845 0.194619 0.920493
    outer loop
      vertex 42.66667 15.33333 9.20568
      vertex 45.33333 15.33333 10.18731
      vertex 45.33333 17.88889 9.64699
    endloop
  endfacet
  facet normal -0.324466 0.178152 0.928969
    outer loop
      vertex 42.66667 15.33333 9.20568
      vertex 45.33333 17.88889 9.64699
      vertex 42.66667 17.88889 8.71559
    endloop
  endfacet
  facet normal -0.441173 0.261366 0.858519
    outer loop
      vertex 45.33333 15.33333 10.18731
      vertex 48.00000 15.33333 11.55765
      vertex 48.00000 17.88889 10.77964
    endloop
  endfacet
  facet normal -0.383742 0.191019 0.903468
    outer loop
      vertex 45.33333 15.33333 10.18731
      vertex 48.00000 17.88889 10.77964
      vertex 45.33333 17.88889 9.64699
    endloop
  endfacet
  facet normal -0.467738 0.240931 0.850396
    outer loop
      vertex 48.00000 15.33333 11.55765
      vertex 50.66667 15.33333 13.02438
      vertex 50.66667 17.88889 12.30035
    endloop
  endfacet
  facet normal -0.478913 0.255669 0.839807
    outer loop
      vertex 48.00000 15.33333 11.55765
      vertex 50.66667 17.88889 12.30035
      vertex 48.00000 17.88889 10.77964
    endloop
  endfacet
  facet normal 0.337484 0.022183 0.941070
    outer loop
      vertex 50.66667 15.33333 13.02438
      vertex 53.33333 15.33333 12.06807
      vertex 53.33333 17.88889 12.00783
    endloop
  endfacet
  facet normal 0.104958 0.271081 0.956817
    outer loop
      vertex 50.66667 15.33333 13.02438
      vertex 53.33333 17.88889 12.00783
      vertex 50.66667 17.88889 12.30035
    endloop
  endfacet
  facet normal 0.230613 -0.272755 0.934035
    outer loop
      vertex 53.33333 15.33333 12.06807
      vertex 56.00000 15.33333 11.40967
      vertex 56.00000 17.88889 12.15594
    endloop
  endfacet
  facet normal -0.055440 0.023529 0.998185
    outer loop
      vertex 53.33333 15.33333 12.06807
      vertex 56.00000 17.88889 12.15594
      vertex 53.33333 17.88889 12.00783
    endloop
  endfacet
  facet normal 0.369417 -0.399526 0.838993
    outer loop
      vertex 56.00000 15.33333 11.40967
      vertex 58.66667 15.33333 10.23551
      vertex 58.66667 17.88889 11.45246
    endloop
  endfacet
  facet normal 0.245480 -0.271734 0.930538
    outer loop
      vertex 56.00000 15.33333 11.40967
      vertex 58.66667 17.88889 11.45246
      vertex 56.00000 17.88889 12.15594
    endloop
  endfacet
  facet normal 0.451375 -0.378094 0.808273
    outer loop
      vertex 58.66667 15.33333 10.23551
      vertex 61.33333 15.33333 8.74633
      vertex 61.33333 17.88889 9.94177
    endloop
  endfacet
  facet normal 0.455370 -0.382775 0.803817
    outer loop
      vertex 58.66667 15.33333 10.23551
      vertex 61.33333 17.88889 9.94177
      vertex 58.66667 17.88889 11.45246
    endloop
  endfacet
  facet normal 0.516146 -0.110997 0.849278
    outer loop
      vertex 61.33333 15.33333 8.74633
      vertex 64.00000 15.33333 7.12567
      vertex 64.00000 17.88889 7.45967
    endloop
  endfacet
  facet normal 0.644582 -0.323944 0.692513
    outer loop
      vertex 61.33333 15.33333 8.74633
      vertex 64.00000 17.88889 7.45967
      vertex 61.33333 17.88889 9.94177
    endloop
  endfacet
  facet normal -0.023431 0.025568 0.999398
    outer loop
      vertex 64.00000 15.33333 7.12567
      vertex 66.66667 15.33333 7.18819
      vertex 66.66667 17.88889 7.12281
    endloop
  endfacet
  facet normal 0.124286 -0.128588 0.983879
    outer loop
      vertex 64.00000 15.33333 7.12567
      vertex 66.66667 17.88889 7.12281
      vertex 64.00000 17.88889 7.45967
    endloop
  endfacet
  facet normal -0.431882 0.191463 0.881374
    outer loop
      vertex 66.66667 15.33333 7.18819
      vertex 69.33333 15.33333 8.49488
      vertex 69.33333 17.88889 7.93973
    endloop
  endfacet
  facet normal -0.292822 0.024454 0.955854
    outer loop
      vertex 66.66667 15.33333 7.18819
      vertex 69.33333 17.88889 7.93973
      vertex 66.66667 17.88889 7.12281
    endloop
  endfacet
  facet normal -0.395906 0.322488 0.859802
    outer loop
      vertex 69.33333 15.33333 8.49488
      vertex 72.00000 15.33333 9.72278
      vertex 72.00000 17.88889 8.76426
    endloop
  endfacet
  facet normal -0.289237 0.203208 0.935440
    outer loop
      vertex 69.33333 15.33333 8.49488
      vertex 72.00000 17.88889 8.76426
      vertex 69.33333 17.88889 7.93973
    endloop
  endfacet
  facet normal -0.307795 0.282803 0.908452
    outer loop
      vertex 72.00000 15.33333 9.72278
      vertex 74.66667 15.33333 10.62628
      vertex 74.66667 17.88889 9.83073
    endloop
  endfacet
  facet normal -0.350674 0.328882 0.876849
    outer loop
      vertex 72.00000 15.33333 9.72278
      vertex 74.66667 17.88889 9.83073
      vertex 72.00000 17.88889 8.76426
    endloop
  endfacet
  facet normal -0.058221 -0.000496 0.998304
    outer loop
      vertex 74.66667 15.33333 10.62628
      vertex 77.33333 15.33333 10.78180
      vertex 77.33333 17.88889 10.78307
    endloop
  endfacet
  facet normal -0.322741 0.281327 0.903711
    outer loop
      vertex 74.66667 15.33333 10.62628
      vertex 77.33333 17.88889 10.78307
      vertex 74.66667 17.88889 9.83073
    endloop
  endfacet
  facet normal -0.305306 0.003942 0.952246
    outer loop
      vertex 77.33333 15.33333 10.78180
      vertex 80.00000 15.33333 11.63678
      vertex 80.00000 17.88889 11.62620
    endloop
  endfacet
  facet normal -0.301464 -0.000474 0.953477
    outer loop
      vertex 77.33333 15.33333 10.78180
      vertex 80.00000 17.88889 11.62620
      vertex 77.33333 17.88889 10.78307
    endloop
  endfacet
  facet normal -0.033978 -0.039363 0.998647
    outer loop
      vertex 80.00000 15.33333 11.63678
      vertex 82.66667 15.33333 11.72751
      vertex 82.66667 17.88889 11.82824
    endloop
  endfacet
  facet normal -0.075548 0.004128 0.997134
    outer loop
      vertex 80.00000 15.33333 11.63678
      vertex 82.66667 17.88889 11.82824
      vertex 80.00000 17.88889 11.62620
    endloop
  endfacet
  facet normal 0.220721 0.015837 0.975208
    outer loop
      vertex 82.66667 15.33333 11.72751
      vertex 85.33333 15.33333 11.12396
      vertex 85.33333 17.88889 11.08246
    endloop
  endfacet
  facet normal 0.269140 -0.037932 0.962354
    outer loop
      vertex 82.66667 15.33333 11.72751
      vertex 85.33333 17.88889 11.08246
      vertex 82.66667 17.88889 11.82824
    endloop
  endfacet
  facet normal 0.181327 -0.039116 0.982645
    outer loop
      vertex 85.33333 15.33333 11.12396
      vertex 88.00000 15.33333 10.63188
      vertex 88.00000 17.88889 10.73361
    endloop
  endfacet
  facet normal 0.129697 0.016100 0.991423
    outer loop
      vertex 85.33333 15.33333 11.12396
      vertex 88.00000 17.88889 10.73361
      vertex 85.33333 17.88889 11.08246
    endloop
  endfacet
  facet normal -0.231147 -0.163759 0.959038
    outer loop
      vertex 88.00000 15.33333 10.63188
      vertex 90.66667 15.33333 11.27460
      vertex 90.66667 17.88889 11.71097
    endloop
  endfacet
  facet normal -0.343884 -0.037350 0.938269
    outer loop
      vertex 88.00000 15.33333 10.63188
      vertex 90.66667 17.88889 11.71097
      vertex 88.00000 17.88889 10.73361
    endloop
  endfacet
  facet normal 0.447467 -0.222322 0.866225
    outer loop
      vertex 90.66667 15.33333 11.27460
      vertex 93.33333 15.33333 9.89708
      vertex 93.33333 17.88889 10.55298
    endloop
  endfacet
  facet normal 0.393516 -0.154737 0.906202
    outer loop
      vertex 90.66667 15.33333 11.27460
      vertex 93.33333 17.88889 10.55298
      vertex 90.66667 17.88889 11.71097
    endloop
  endfacet
  facet normal 0.465923 -0.235895 0.852801
    outer loop
      vertex 93.33333 15.33333 9.89708
      vertex 96.00000 15.33333 8.44016
      vertex 96.00000 17.88889 9.14706
    endloop
  endfacet
  facet normal 0.454798 -0.221401 0.862636
    outer loop
      vertex 93.33333 15.33333 9.89708
      vertex 96.00000 17.88889 9.14706
      vertex 93.33333 17.88889 10.55298
    endloop
  endfacet
  facet normal 0.413731 -0.287157 0.863926
    outer loop
      vertex 0.00000 17.88889 9.14706
      vertex 2.66667 17.88889 7.87000
      vertex 2.66667 20.44444 8.71943
    endloop
  endfacet
  facet normal 0.360096 -0.224221 0.905569
    outer loop
      vertex 0.00000 17.88889 9.14706
      vertex 2.66667 20.44444 8.71943
      vertex 0.00000 20.44444 9.77982
    endloop
  endfacet
  facet normal -0.016118 -0.235448 0.971753
    outer loop
      vertex 2.66667 17.88889 7.87000
      vertex 5.33333 17.88889 7.91423
      vertex 5.33333 20.44444 8.53342
    endloop
  endfacet
  facet normal 0.066049 -0.314730 0.946880
    outer loop
      vertex 2.66667 17.88889 7.87000
      vertex 5.33333 20.44444 8.53342
      vertex 2.66667 20.44444 8.71943
    endloop
  endfacet
  facet normal 0.085559 0.183648 0.979262
    outer loop
      vertex 5.33333 17.88889 7.91423
      vertex 8.00000 17.88889 7.68124
      vertex 8.00000 20.44444 7.20198
    endloop
  endfacet
  facet normal 0.436565 -0.211854 0.874373
    outer loop
      vertex 5.33333 17.88889 7.91423
      vertex 8.00000 20.44444 7.20198
      vertex 5.33333 20.44444 8.53342
    endloop
  endfacet
  facet normal -0.360536 0.377148 0.853096
    outer loop
      vertex 8.00000 17.88889 7.68124
      vertex 10.66667 17.88889 8.80823
      vertex 10.66667 20.44444 7.67844
    endloop
  endfacet
  facet normal -0.172964 0.181545 0.968052
    outer loop
      vertex 8.00000 17.88889 7.68124
      vertex 10.66667 20.44444 7.67844
      vertex 8.00000 20.44444 7.20198
    endloop
  endfacet
  facet normal -0.375709 0.389925 0.840715
    outer loop
      vertex 10.66667 17.88889 8.80823
      vertex 13.33333 17.88889 9.99994
      vertex 13.33333 20.44444 8.81467
    endloop
  endfacet
  facet normal -0.363105 0.376745 0.852184
    outer loop
      vertex 10.66667 17.88889 8.80823
      vertex 13.33333 20.44444 8.81467
      vertex 10.66667 20.44444 7.67844
    endloop
  endfacet
  facet normal -0.621030 0.269095 0.736145
    outer loop
      vertex 13.33333 17.88889 9.99994
      vertex 16.00000 17.88889 12.24961
      vertex 16.00000 20.44444 11.31544
    endloop
  endfacet
  facet normal -0.647975 0.320469 0.690961
    outer loop
      vertex 13.33333 17.88889 9.99994
      vertex 16.00000 20.44444 11.31544
      vertex 13.33333 20.44444 8.81467
    endloop
  endfacet
  facet normal -0.247540 0.218278 0.943970
    outer loop
      vertex 16.00000 17.88889 12.24961
      vertex 18.66667 17.88889 12.94890
      vertex 18.66667 20.44444 12.35797
    endloop
  endfacet
  facet normal -0.344683 0.322287 0.881660
    outer loop
      vertex 16.00000 17.88889 12.24961
      vertex 18.66667 20.44444 12.35797
      vertex 16.00000 20.44444 11.31544
    endloop
  endfacet
  facet normal 0.326859 -0.160871 0.931281
    outer loop
      vertex 18.66667 17.88889 12.94890
      vertex 21.33333 17.88889 12.01296
      vertex 21.33333 20.44444 12.45441
    endloop
  endfacet
  facet normal -0.035214 0.225150 0.973688
    outer loop
      vertex 18.66667 17.88889 12.94890
      vertex 21.33333 20.44444 12.45441
      vertex 18.66667 20.44444 12.35797
    endloop
  endfacet
  facet normal 0.375831 -0.289651 0.880258
    outer loop
      vertex 21.33333 17.88889 12.01296
      vertex 24.00000 17.88889 10.87441
      vertex 24.00000 20.44444 11.71532
    endloop
  endfacet
  facet normal 0.263464 -0.164207 0.950591
    outer loop
      vertex 21.33333 17.88889 12.01296
      vertex 24.00000 20.44444 11.71532
      vertex 21.33333 20.44444 12.45441
    endloop
  endfacet
  facet normal 0.227361 -0.318835 0.920136
    outer loop
      vertex 24.00000 17.88889 10.87441
      vertex 26.66667 17.88889 10.21549
      vertex 26.66667 20.44444 11.10101
    endloop
  endfacet
  facet normal 0.213766 -0.305341 0.927939
    outer loop
      vertex 24.00000 17.88889 10.87441
      vertex 26.66667 20.44444 11.10101
      vertex 24.00000 20.44444 11.71532
    endloop
  endfacet
  facet normal 0.318504 -0.175844 0.931469
    outer loop
      vertex 26.66667 17.88889 10.21549
      vertex 29.33333 17.88889 9.30366
      vertex 29.33333 20.44444 9.78610
    endloop
  endfacet
  facet normal 0.422325 -0.296779 0.856483
    outer loop
      vertex 26.66667 17.88889 10.21549
      vertex 29.33333 20.44444 9.78610
      vertex 26.66667 20.44444 11.10101
    endloop
  endfacet
  facet normal 0.389175 -0.045082 0.920060
    outer loop
      vertex 29.33333 17.88889 9.30366
      vertex 32.00000 17.88889 8.17569
      vertex 32.00000 20.44444 8.30091
    endloop
  endfacet
  facet normal 0.480085 -0.162729 0.861996
    outer loop
      vertex 29.33333 17.88889 9.30366
      vertex 32.00000 20.44444 8.30091
      vertex 29.33333 20.44444 9.78610
    endloop
  endfacet
  facet normal -0.116032 0.019169 0.993061
    outer loop
      vertex 32.00000 17.88889 8.17569
      vertex 34.66667 17.88889 8.48727
      vertex 34.66667 20.44444 8.43794
    endloop
  endfacet
  facet normal -0.051257 -0.048876 0.997489
    outer loop
      vertex 32.00000 17.88889 8.17569
      vertex 34.66667 20.44444 8.43794
      vertex 32.00000 20.44444 8.30091
    endloop
  endfacet
  facet normal -0.129744 -0.038782 0.990789
    outer loop
      vertex 34.66667 17.88889 8.48727
      vertex 37.33333 17.88889 8.83647
      vertex 37.33333 20.44444 8.93650
    endloop
  endfacet
  facet normal -0.183743 0.018971 0.982791
    outer loop
      vertex 34.66667 17.88889 8.48727
      vertex 37.33333 20.44444 8.93650
      vertex 34.66667 20.44444 8.43794
    endloop
  endfacet
  facet normal -0.049764 0.062405 0.996809
    outer loop
      vertex 37.33333 17.88889 8.83647
      vertex 40.00000 17.88889 8.96960
      vertex 40.00000 20.44444 8.80961
    endloop
  endfacet
  facet normal 0.047494 -0.039068 0.998107
    outer loop
      vertex 37.33333 17.88889 8.83647
      vertex 40.00000 20.44444 8.80961
      vertex 37.33333 20.44444 8.93650
    endloop
  endfacet
  facet normal 0.094480 0.085182 0.991876
    outer loop
      vertex 40.00000 17.88889 8.96960
      vertex 42.66667 17.88889 8.71559
      vertex 42.66667 20.44444 8.49612
    endloop
  endfacet
  facet normal 0.116530 0.062057 0.991247
    outer loop
      vertex 40.00000 17.88889 8.96960
      vertex 42.66667 20.44444 8.49612
      vertex 40.00000 20.44444 8.80961
    endloop
  endfacet
  facet normal -0.328689 0.079831 0.941058
    outer loop
      vertex 42.66667 17.88889 8.71559
      vertex 45.33333 17.88889 9.64699
      vertex 45.33333 20.44444 9.43020
    endloop
  endfacet
  facet normal -0.329506 0.080786 0.940691
    outer loop
      vertex 42.66667 17.88889 8.71559
      vertex 45.33333 20.44444 9.43020
      vertex 42.66667 20.44444 8.49612
    endloop
  endfacet
  facet normal -0.380437 0.230242 0.895688
    outer loop
      vertex 45.33333 17.88889 9.64699
      vertex 48.00000 17.88889 10.77964
      vertex 48.00000 20.44444 10.12272
    endloop
  endfacet
  facet normal -0.250514 0.081832 0.964648
    outer loop
      vertex 45.33333 17.88889 9.64699
      vertex 48.00000 20.44444 10.12272
      vertex 45.33333 20.44444 9.43020
    endloop
  endfacet
  facet normal -0.469189 0.320835 0.822756
    outer loop
      vertex 48.00000 17.88889 10.77964
      vertex 50.66667 17.88889 12.30035
      vertex 50.66667 20.44444 11.30381
    endloop
  endfacet
  facet normal -0.394223 0.228800 0.890078
    outer loop
      vertex 48.00000 17.88889 10.77964
      vertex 50.66667 20.44444 11.30381
      vertex 48.00000 20.44444 10.12272
    endloop
  endfacet
  facet normal 0.107617 0.161115 0.981051
    outer loop
      vertex 50.66667 17.88889 12.30035
      vertex 53.33333 17.88889 12.00783
      vertex 53.33333 20.44444 11.58814
    endloop
  endfacet
  facet normal -0.098852 0.361526 0.927107
    outer loop
      vertex 50.66667 17.88889 12.30035
      vertex 53.33333 20.44444 11.58814
      vertex 50.66667 20.44444 11.30381
    endloop
  endfacet
  facet normal -0.055078 -0.116567 0.991654
    outer loop
      vertex 53.33333 17.88889 12.00783
      vertex 56.00000 17.88889 12.15594
      vertex 56.00000 20.44444 12.45634
    endloop
  endfacet
  facet normal -0.305873 0.154289 0.939487
    outer loop
      vertex 53.33333 17.88889 12.00783
      vertex 56.00000 20.44444 12.45634
      vertex 53.33333 20.44444 11.58814
    endloop
  endfacet
  facet normal 0.241873 -0.317586 0.916862
    outer loop
      vertex 56.00000 17.88889 12.15594
      vertex 58.66667 17.88889 11.45246
      vertex 58.66667 20.44444 12.33766
    endloop
  endfacet
  facet normal 0.044158 -0.116630 0.992193
    outer loop
      vertex 56.00000 17.88889 12.15594
      vertex 58.66667 20.44444 12.33766
      vertex 56.00000 20.44444 12.45634
    endloop
  endfacet
  facet normal 0.453980 -0.389513 0.801362
    outer loop
      vertex 58.66667 17.88889 11.45246
      vertex 61.33333 17.88889 9.94177
      vertex 61.33333 20.44444 11.18393
    endloop
  endfacet
  facet normal 0.378417 -0.302964 0.874650
    outer loop
      vertex 58.66667 17.88889 11.45246
      vertex 61.33333 20.44444 11.18393
      vertex 58.66667 20.44444 12.33766
    endloop
  endfacet
  facet normal 0.659344 -0.251941 0.708373
    outer loop
      vertex 61.33333 17.88889 9.94177
      vertex 64.00000 17.88889 7.45967
      vertex 64.00000 20.44444 8.36858
    endloop
  endfacet
  facet normal 0.688570 -0.317014 0.652206
    outer loop
      vertex 61.33333 17.88889 9.94177
      vertex 64.00000 20.44444 8.36858
      vertex 61.33333 20.44444 11.18393
    endloop
  endfacet
  facet normal 0.123138 -0.186056 0.974792
    outer loop
      vertex 64.00000 17.88889 7.45967
      vertex 66.66667 17.88889 7.12281
      vertex 66.66667 20.44444 7.61058
    endloop
  endfacet
  facet normal 0.258698 -0.323691 0.910110
    outer loop
      vertex 64.00000 17.88889 7.45967
      vertex 66.66667 20.44444 7.61058
      vertex 64.00000 20.44444 8.36858
    endloop
  endfacet
  facet normal -0.291581 0.095137 0.951803
    outer loop
      vertex 66.66667 17.88889 7.12281
      vertex 69.33333 17.88889 7.93973
      vertex 69.33333 20.44444 7.68429
    endloop
  endfacet
  facet normal -0.027141 -0.187413 0.981906
    outer loop
      vertex 66.66667 17.88889 7.12281
      vertex 69.33333 20.44444 7.68429
      vertex 66.66667 20.44444 7.61058
    endloop
  endfacet
  facet normal -0.279084 0.327746 0.902604
    outer loop
      vertex 69.33333 17.88889 7.93973
      vertex 72.00000 17.88889 8.76426
      vertex 72.00000 20.44444 7.83631
    endloop
  endfacet
  facet normal -0.056634 0.099300 0.993445
    outer loop
      vertex 69.33333 17.88889 7.93973
      vertex 72.00000 20.44444 7.83631
      vertex 69.33333 20.44444 7.68429
    endloop
  endfacet
  facet normal -0.344697 0.371895 0.861904
    outer loop
      vertex 72.00000 17.88889 8.76426
      vertex 74.66667 17.88889 9.83073
      vertex 74.66667 20.44444 8.72806
    endloop
  endfacet
  facet normal -0.299861 0.325601 0.896698
    outer loop
      vertex 72.00000 17.88889 8.76426
      vertex 74.66667 20.44444 8.72806
      vertex 72.00000 20.44444 7.83631
    endloop
  endfacet
  facet normal -0.334085 0.115213 0.935475
    outer loop
      vertex 74.66667 17.88889 9.83073
      vertex 77.33333 17.88889 10.78307
      vertex 77.33333 20.44444 10.46833
    endloop
  endfacet
  facet normal -0.513993 0.339836 0.787605
    outer loop
      vertex 74.66667 17.88889 9.83073
      vertex 77.33333 20.44444 10.46833
      vertex 74.66667 20.44444 8.72806
    endloop
  endfacet
  facet normal -0.300915 0.060332 0.951741
    outer loop
      vertex 77.33333 17.88889 10.78307
      vertex 80.00000 17.88889 11.62620
      vertex 80.00000 20.44444 11.46420
    endloop
  endfacet
  facet normal -0.347545 0.114616 0.930632
    outer loop
      vertex 77.33333 17.88889 10.78307
      vertex 80.00000 20.44444 11.46420
      vertex 77.33333 20.44444 10.46833
    endloop
  endfacet
  facet normal -0.075541 -0.014201 0.997042
    outer loop
      vertex 80.00000 17.88889 11.62620
      vertex 82.66667 17.88889 11.82824
      vertex 82.66667 20.44444 11.86464
    endloop
  endfacet
  facet normal -0.148209 0.062566 0.986975
    outer loop
      vertex 80.00000 17.88889 11.62620
      vertex 82.66667 20.44444 11.86464
      vertex 80.00000 20.44444 11.46420
    endloop
  endfacet
  facet normal 0.269262 -0.022997 0.962792
    outer loop
      vertex 82.66667 17.88889 11.82824
      vertex 85.33333 17.88889 11.08246
      vertex 85.33333 20.44444 11.14350
    endloop
  endfacet
  facet normal 0.261026 -0.013748 0.965234
    outer loop
      vertex 82.66667 17.88889 11.82824
      vertex 85.33333 20.44444 11.14350
      vertex 82.66667 20.44444 11.86464
    endloop
  endfacet
  facet normal 0.129564 -0.047987 0.990409
    outer loop
      vertex 85.33333 17.88889 11.08246
      vertex 88.00000 17.88889 10.73361
      vertex 88.00000 20.44444 10.85743
    endloop
  endfacet
  facet normal 0.106634 -0.023742 0.994015
    outer loop
      vertex 85.33333 17.88889 11.08246
      vertex 88.00000 20.44444 10.85743
      vertex 85.33333 20.44444 11.14350
    endloop
  endfacet
  facet normal -0.344105 0.010739 0.938870
    outer loop
      vertex 88.00000 17.88889 10.73361
      vertex 90.66667 17.88889 11.71097
      vertex 90.66667 20.44444 11.68174
    endloop
  endfacet
  facet normal -0.295012 -0.046241 0.954374
    outer loop
      vertex 88.00000 17.88889 10.73361
      vertex 90.66667 20.44444 11.68174
      vertex 88.00000 20.44444 10.85743
    endloop
  endfacet
  facet normal 0.395911 -0.109661 0.911718
    outer loop
      vertex 90.66667 17.88889 11.71097
      vertex 93.33333 17.88889 10.55298
      vertex 93.33333 20.44444 10.86036
    endloop
  endfacet
  facet normal 0.294353 0.010930 0.955634
    outer loop
      vertex 90.66667 17.88889 11.71097
      vertex 93.33333 20.44444 10.86036
      vertex 90.66667 20.44444 11.68174
    endloop
  endfacet
  facet normal 0.455573 -0.213954 0.864105
    outer loop
      vertex 93.33333 17.88889 10.55298
      vertex 96.00000 17.88889 9.14706
      vertex 96.00000 20.44444 9.77982
    endloop
  endfacet
  facet normal 0.373231 -0.110789 0.921099
    outer loop
      vertex 93.33333 17.88889 10.55298
      vertex 96.00000 20.44444 9.77982
      vertex 93.33333 20.44444 10.86036
    endloop
  endfacet
  facet normal 0.354291 -0.283982 0.890972
    outer loop
      vertex 0.00000 20.44444 9.77982
      vertex 2.66667 20.44444 8.71943
      vertex 2.66667 23.00000 9.53397
    endloop
  endfacet
  facet normal 0.235406 -0.153313 0.959729
    outer loop
      vertex 0.00000 20.44444 9.77982
      vertex 2.66667 23.00000 9.53397
      vertex 0.00000 23.00000 10.18806
    endloop
  endfacet
  facet normal 0.066411 -0.298562 0.952077
    outer loop
      vertex 2.66667 20.44444 8.71943
      vertex 5.33333 20.44444 8.53342
      vertex 5.33333 23.00000 9.33482
    endloop
  endfacet
  facet normal 0.070975 -0.302914 0.950371
    outer loop
      vertex 2.66667 20.44444 8.71943
      vertex 5.33333 23.00000 9.33482
      vertex 2.66667 23.00000 9.53397
    endloop
  endfacet
  facet normal 0.445850 -0.061848 0.892969
    outer loop
      vertex 5.33333 20.44444 8.53342
      vertex 8.00000 20.44444 7.20198
      vertex 8.00000 23.00000 7.37898
    endloop
  endfacet
  facet normal 0.573372 -0.245152 0.781758
    outer loop
      vertex 5.33333 20.44444 8.53342
      vertex 8.00000 23.00000 7.37898
      vertex 5.33333 23.00000 9.33482
    endloop
  endfacet
  facet normal -0.171693 0.217072 0.960938
    outer loop
      vertex 8.00000 20.44444 7.20198
      vertex 10.66667 20.44444 7.67844
      vertex 10.66667 23.00000 7.10115
    endloop
  endfacet
  facet normal 0.103380 -0.068725 0.992265
    outer loop
      vertex 8.00000 20.44444 7.20198
      vertex 10.66667 23.00000 7.10115
      vertex 8.00000 23.00000 7.37898
    endloop
  endfacet
  facet normal -0.373012 0.307363 0.875437
    outer loop
      vertex 10.66667 20.44444 7.67844
      vertex 13.33333 20.44444 8.81467
      vertex 13.33333 23.00000 7.91742
    endloop
  endfacet
  facet normal -0.286098 0.211133 0.934650
    outer loop
      vertex 10.66667 20.44444 7.67844
      vertex 13.33333 23.00000 7.91742
      vertex 10.66667 23.00000 7.10115
    endloop
  endfacet
  facet normal -0.648759 0.317063 0.691797
    outer loop
      vertex 13.33333 20.44444 8.81467
      vertex 16.00000 20.44444 11.31544
      vertex 16.00000 23.00000 10.14418
    endloop
  endfacet
  facet normal -0.618875 0.260211 0.741137
    outer loop
      vertex 13.33333 20.44444 8.81467
      vertex 16.00000 23.00000 10.14418
      vertex 13.33333 23.00000 7.91742
    endloop
  endfacet
  facet normal -0.334680 0.393867 0.856071
    outer loop
      vertex 16.00000 20.44444 11.31544
      vertex 18.66667 20.44444 12.35797
      vertex 18.66667 23.00000 11.18219
    endloop
  endfacet
  facet normal -0.333589 0.392778 0.856997
    outer loop
      vertex 16.00000 20.44444 11.31544
      vertex 18.66667 23.00000 11.18219
      vertex 16.00000 23.00000 10.14418
    endloop
  endfacet
  facet normal -0.036140 0.008110 0.999314
    outer loop
      vertex 18.66667 20.44444 12.35797
      vertex 21.33333 20.44444 12.45441
      vertex 21.33333 23.00000 12.43367
    endloop
  endfacet
  facet normal -0.392189 0.384485 0.835679
    outer loop
      vertex 18.66667 20.44444 12.35797
      vertex 21.33333 23.00000 12.43367
      vertex 18.66667 23.00000 11.18219
    endloop
  endfacet
  facet normal 0.258142 -0.256668 0.931388
    outer loop
      vertex 21.33333 20.44444 12.45441
      vertex 24.00000 20.44444 11.71532
      vertex 24.00000 23.00000 12.41957
    endloop
  endfacet
  facet normal 0.005287 0.008115 0.999953
    outer loop
      vertex 21.33333 20.44444 12.45441
      vertex 24.00000 23.00000 12.41957
      vertex 21.33333 23.00000 12.43367
    endloop
  endfacet
  facet normal 0.208364 -0.372127 0.904492
    outer loop
      vertex 24.00000 20.44444 11.71532
      vertex 26.66667 20.44444 11.10101
      vertex 26.66667 23.00000 12.15242
    endloop
  endfacet
  facet normal 0.096134 -0.264442 0.959598
    outer loop
      vertex 24.00000 20.44444 11.71532
      vertex 26.66667 23.00000 12.15242
      vertex 24.00000 23.00000 12.41957
    endloop
  endfacet
  facet normal 0.427083 -0.259644 0.866132
    outer loop
      vertex 26.66667 20.44444 11.10101
      vertex 29.33333 20.44444 9.78610
      vertex 29.33333 23.00000 10.55219
    endloop
  endfacet
  facet normal 0.485242 -0.332682 0.808618
    outer loop
      vertex 26.66667 20.44444 11.10101
      vertex 29.33333 23.00000 10.55219
      vertex 26.66667 23.00000 12.15242
    endloop
  endfacet
  facet normal 0.478665 -0.179526 0.859447
    outer loop
      vertex 29.33333 20.44444 9.78610
      vertex 32.00000 20.44444 8.30091
      vertex 32.00000 23.00000 8.83473
    endloop
  endfacet
  facet normal 0.525047 -0.244385 0.815231
    outer loop
      vertex 29.33333 20.44444 9.78610
      vertex 32.00000 23.00000 8.83473
      vertex 29.33333 23.00000 10.55219
    endloop
  endfacet
  facet normal -0.051304 -0.023695 0.998402
    outer loop
      vertex 32.00000 20.44444 8.30091
      vertex 34.66667 20.44444 8.43794
      vertex 34.66667 23.00000 8.49859
    endloop
  endfacet
  facet normal 0.122460 -0.202933 0.971505
    outer loop
      vertex 32.00000 20.44444 8.30091
      vertex 34.66667 23.00000 8.49859
      vertex 32.00000 23.00000 8.83473
    endloop
  endfacet
  facet normal -0.183769 0.008766 0.982930
    outer loop
      vertex 34.66667 20.44444 8.43794
      vertex 37.33333 20.44444 8.93650
      vertex 37.33333 23.00000 8.91371
    endloop
  endfacet
  facet normal -0.153776 -0.023444 0.987828
    outer loop
      vertex 34.66667 20.44444 8.43794
      vertex 37.33333 23.00000 8.91371
      vertex 34.66667 23.00000 8.49859
    endloop
  endfacet
  facet normal 0.047455 0.056141 0.997294
    outer loop
      vertex 37.33333 20.44444 8.93650
      vertex 40.00000 20.44444 8.80961
      vertex 40.00000 23.00000 8.66575
    endloop
  endfacet
  facet normal 0.092582 0.008879 0.995665
    outer loop
      vertex 37.33333 20.44444 8.93650
      vertex 40.00000 23.00000 8.66575
      vertex 37.33333 23.00000 8.91371
    endloop
  endfacet
  facet normal 0.116703 0.029826 0.992719
    outer loop
      vertex 40.00000 20.44444 8.80961
      vertex 42.66667 20.44444 8.49612
      vertex 42.66667 23.00000 8.41934
    endloop
  endfacet
  facet normal 0.091867 0.055966 0.994197
    outer loop
      vertex 40.00000 20.44444 8.80961
      vertex 42.66667 23.00000 8.41934
      vertex 40.00000 23.00000 8.66575
    endloop
  endfacet
  facet normal -0.330575 0.008357 0.943743
    outer loop
      vertex 42.66667 20.44444 8.49612
      vertex 45.33333 20.44444 9.43020
      vertex 45.33333 23.00000 9.40757
    endloop
  endfacet
  facet normal -0.347355 0.028161 0.937311
    outer loop
      vertex 42.66667 20.44444 8.49612
      vertex 45.33333 23.00000 9.40757
      vertex 42.66667 23.00000 8.41934
    endloop
  endfacet
  facet normal -0.248782 0.142766 0.957980
    outer loop
      vertex 45.33333 20.44444 9.43020
      vertex 48.00000 20.44444 10.12272
      vertex 48.00000 23.00000 9.74187
    endloop
  endfacet
  facet normal -0.124384 0.008786 0.992195
    outer loop
      vertex 45.33333 20.44444 9.43020
      vertex 48.00000 23.00000 9.74187
      vertex 45.33333 23.00000 9.40757
    endloop
  endfacet
  facet normal -0.382306 0.329812 0.863172
    outer loop
      vertex 48.00000 20.44444 10.12272
      vertex 50.66667 20.44444 11.30381
      vertex 50.66667 23.00000 10.32735
    endloop
  endfacet
  facet normal -0.212211 0.144043 0.966550
    outer loop
      vertex 48.00000 20.44444 10.12272
      vertex 50.66667 23.00000 10.32735
      vertex 48.00000 23.00000 9.74187
    endloop
  endfacet
  facet normal -0.102771 0.245757 0.963868
    outer loop
      vertex 50.66667 20.44444 11.30381
      vertex 53.33333 20.44444 11.58814
      vertex 53.33333 23.00000 10.93655
    endloop
  endfacet
  facet normal -0.208704 0.349065 0.913562
    outer loop
      vertex 50.66667 20.44444 11.30381
      vertex 53.33333 23.00000 10.93655
      vertex 50.66667 23.00000 10.32735
    endloop
  endfacet
  facet normal -0.308974 0.062573 0.949010
    outer loop
      vertex 53.33333 20.44444 11.58814
      vertex 56.00000 20.44444 12.45634
      vertex 56.00000 23.00000 12.28784
    endloop
  endfacet
  facet normal -0.440756 0.221772 0.869799
    outer loop
      vertex 53.33333 20.44444 11.58814
      vertex 56.00000 23.00000 12.28784
      vertex 53.33333 23.00000 10.93655
    endloop
  endfacet
  facet normal 0.044230 -0.101887 0.993812
    outer loop
      vertex 56.00000 20.44444 12.45634
      vertex 58.66667 20.44444 12.33766
      vertex 58.66667 23.00000 12.59966
    endloop
  endfacet
  facet normal -0.115893 0.065348 0.991110
    outer loop
      vertex 56.00000 20.44444 12.45634
      vertex 58.66667 23.00000 12.59966
      vertex 56.00000 23.00000 12.28784
    endloop
  endfacet
  facet normal 0.377480 -0.310294 0.872483
    outer loop
      vertex 58.66667 20.44444 12.33766
      vertex 61.33333 20.44444 11.18393
      vertex 61.33333 23.00000 12.09280
    endloop
  endfacet
  facet normal 0.185790 -0.100211 0.977466
    outer loop
      vertex 58.66667 20.44444 12.33766
      vertex 61.33333 23.00000 12.09280
      vertex 58.66667 23.00000 12.59966
    endloop
  endfacet
  facet normal 0.686705 -0.324599 0.650440
    outer loop
      vertex 61.33333 20.44444 11.18393
      vertex 64.00000 20.44444 8.36858
      vertex 64.00000 23.00000 9.64392
    endloop
  endfacet
  facet normal 0.654314 -0.253398 0.712505
    outer loop
      vertex 61.33333 20.44444 11.18393
      vertex 64.00000 23.00000 9.64392
      vertex 61.33333 23.00000 12.09280
    endloop
  endfacet
  facet normal 0.254844 -0.362285 0.896551
    outer loop
      vertex 64.00000 20.44444 8.36858
      vertex 66.66667 20.44444 7.61058
      vertex 66.66667 23.00000 8.64325
    endloop
  endfacet
  facet normal 0.318300 -0.423306 0.848232
    outer loop
      vertex 64.00000 20.44444 8.36858
      vertex 66.66667 23.00000 8.64325
      vertex 64.00000 23.00000 9.64392
    endloop
  endfacet
  facet normal -0.027570 -0.066462 0.997408
    outer loop
      vertex 66.66667 20.44444 7.61058
      vertex 69.33333 20.44444 7.68429
      vertex 69.33333 23.00000 7.85458
    endloop
  endfacet
  facet normal 0.264449 -0.361318 0.894157
    outer loop
      vertex 66.66667 20.44444 7.61058
      vertex 69.33333 23.00000 7.85458
      vertex 66.66667 23.00000 8.64325
    endloop
  endfacet
  facet normal -0.055160 0.246390 0.967600
    outer loop
      vertex 69.33333 20.44444 7.68429
      vertex 72.00000 20.44444 7.83631
      vertex 72.00000 23.00000 7.18556
    endloop
  endfacet
  facet normal 0.242834 -0.064498 0.967921
    outer loop
      vertex 69.33333 20.44444 7.68429
      vertex 72.00000 23.00000 7.18556
      vertex 69.33333 23.00000 7.85458
    endloop
  endfacet
  facet normal -0.288853 0.412857 0.863779
    outer loop
      vertex 72.00000 20.44444 7.83631
      vertex 74.66667 20.44444 8.72806
      vertex 74.66667 23.00000 7.50659
    endloop
  endfacet
  facet normal -0.115877 0.245104 0.962547
    outer loop
      vertex 72.00000 20.44444 7.83631
      vertex 74.66667 23.00000 7.50659
      vertex 72.00000 23.00000 7.18556
    endloop
  endfacet
  facet normal -0.532671 0.223689 0.816226
    outer loop
      vertex 74.66667 20.44444 8.72806
      vertex 77.33333 20.44444 10.46833
      vertex 77.33333 23.00000 9.76797
    endloop
  endfacet
  facet normal -0.607655 0.342490 0.716558
    outer loop
      vertex 74.66667 20.44444 8.72806
      vertex 77.33333 23.00000 9.76797
      vertex 74.66667 23.00000 7.50659
    endloop
  endfacet
  facet normal -0.345383 0.159309 0.924841
    outer loop
      vertex 77.33333 20.44444 10.46833
      vertex 80.00000 20.44444 11.46420
      vertex 80.00000 23.00000 11.02399
    endloop
  endfacet
  facet normal -0.413585 0.240643 0.878088
    outer loop
      vertex 77.33333 20.44444 10.46833
      vertex 80.00000 23.00000 11.02399
      vertex 77.33333 23.00000 9.76797
    endloop
  endfacet
  facet normal -0.148110 0.072416 0.986316
    outer loop
      vertex 80.00000 20.44444 11.46420
      vertex 82.66667 20.44444 11.86464
      vertex 82.66667 23.00000 11.67701
    endloop
  endfacet
  facet normal -0.234593 0.165018 0.957985
    outer loop
      vertex 80.00000 20.44444 11.46420
      vertex 82.66667 23.00000 11.67701
      vertex 80.00000 23.00000 11.02399
    endloop
  endfacet
  facet normal 0.260621 -0.057404 0.963733
    outer loop
      vertex 82.66667 20.44444 11.86464
      vertex 85.33333 20.44444 11.14350
      vertex 85.33333 23.00000 11.29572
    endloop
  endfacet
  facet normal 0.141172 0.072490 0.987328
    outer loop
      vertex 82.66667 20.44444 11.86464
      vertex 85.33333 23.00000 11.29572
      vertex 82.66667 23.00000 11.67701
    endloop
  endfacet
  facet normal 0.105921 -0.117870 0.987364
    outer loop
      vertex 85.33333 20.44444 11.14350
      vertex 88.00000 20.44444 10.85743
      vertex 88.00000 23.00000 11.16251
    endloop
  endfacet
  facet normal 0.049803 -0.059385 0.996992
    outer loop
      vertex 85.33333 20.44444 11.14350
      vertex 88.00000 23.00000 11.16251
      vertex 85.33333 23.00000 11.29572
    endloop
  endfacet
  facet normal -0.294296 0.083535 0.952057
    outer loop
      vertex 88.00000 20.44444 10.85743
      vertex 90.66667 20.44444 11.68174
      vertex 90.66667 23.00000 11.45751
    endloop
  endfacet
  facet normal -0.109188 -0.117829 0.987013
    outer loop
      vertex 88.00000 20.44444 10.85743
      vertex 90.66667 23.00000 11.45751
      vertex 88.00000 23.00000 11.16251
    endloop
  endfacet
  facet normal 0.294361 -0.008062 0.955660
    outer loop
      vertex 90.66667 20.44444 11.68174
      vertex 93.33333 20.44444 10.86036
      vertex 93.33333 23.00000 10.88192
    endloop
  endfacet
  facet normal 0.210216 0.085453 0.973913
    outer loop
      vertex 90.66667 20.44444 11.68174
      vertex 93.33333 23.00000 10.88192
      vertex 90.66667 23.00000 11.45751
    endloop
  endfacet
  facet normal 0.371494 -0.146457 0.916811
    outer loop
      vertex 93.33333 20.44444 10.86036
      vertex 96.00000 20.44444 9.77982
      vertex 96.00000 23.00000 10.18806
    endloop
  endfacet
  facet normal 0.251804 -0.008164 0.967744
    outer loop
      vertex 93.33333 20.44444 10.86036
      vertex 96.00000 23.00000 10.18806
      vertex 93.33333 23.00000 10.88192
    endloop
  endfacet
  facet normal 0.232252 -0.222465 0.946873
    outer loop
      vertex 0.00000 23.00000 10.18806
      vertex 2.66667 23.00000 9.53397
      vertex 2.66667 25.55556 10.13439
    endloop
  endfacet
  facet normal 0.090136 -0.073196 0.993236
    outer loop
      vertex 0.00000 23.00000 10.18806
      vertex 2.66667 25.55556 10.13439
      vertex 0.00000 25.55556 10.37639
    endloop
  endfacet
  facet normal 0.071872 -0.262044 0.962376
    outer loop
      vertex 2.66667 23.00000 9.53397
      vertex 5.33333 23.00000 9.33482
      vertex 5.33333 25.55556 10.03067
    endloop
  endfacet
  facet normal 0.037837 -0.228555 0.972795
    outer loop
      vertex 2.66667 23.00000 9.53397
      vertex 5.33333 25.55556 10.03067
      vertex 2.66667 25.55556 10.13439
    endloop
  endfacet
  facet normal 0.577213 -0.217859 0.786996
    outer loop
      vertex 5.33333 23.00000 9.33482
      vertex 8.00000 23.00000 7.37898
      vertex 8.00000 25.55556 8.08642
    endloop
  endfacet
  facet normal 0.575371 -0.214879 0.789161
    outer loop
      vertex 5.33333 23.00000 9.33482
      vertex 8.00000 25.55556 8.08642
      vertex 5.33333 25.55556 10.03067
    endloop
  endfacet
  facet normal 0.103482 -0.052632 0.993238
    outer loop
      vertex 8.00000 23.00000 7.37898
      vertex 10.66667 23.00000 7.10115
      vertex 10.66667 25.55556 7.23657
    endloop
  endfacet
  facet normal 0.293605 -0.255032 0.921279
    outer loop
      vertex 8.00000 23.00000 7.37898
      vertex 10.66667 25.55556 7.23657
      vertex 8.00000 25.55556 8.08642
    endloop
  endfacet
  facet normal -0.290111 0.132631 0.947758
    outer loop
      vertex 10.66667 23.00000 7.10115
      vertex 13.33333 23.00000 7.91742
      vertex 13.33333 25.55556 7.55979
    endloop
  endfacet
  facet normal -0.120161 -0.052533 0.991364
    outer loop
      vertex 10.66667 23.00000 7.10115
      vertex 13.33333 25.55556 7.55979
      vertex 10.66667 25.55556 7.23657
    endloop
  endfacet
  facet normal -0.608537 0.313999 0.728757
    outer loop
      vertex 13.33333 23.00000 7.91742
      vertex 16.00000 23.00000 10.14418
      vertex 16.00000 25.55556 9.04307
    endloop
  endfacet
  facet normal -0.482498 0.121392 0.867444
    outer loop
      vertex 13.33333 23.00000 7.91742
      vertex 16.00000 25.55556 9.04307
      vertex 13.33333 25.55556 7.55979
    endloop
  endfacet
  facet normal -0.320325 0.469246 0.822922
    outer loop
      vertex 16.00000 23.00000 10.14418
      vertex 18.66667 23.00000 11.18219
      vertex 18.66667 25.55556 9.72496
    endloop
  endfacet
  facet normal -0.228618 0.385221 0.894057
    outer loop
      vertex 16.00000 23.00000 10.14418
      vertex 18.66667 25.55556 9.72496
      vertex 16.00000 25.55556 9.04307
    endloop
  endfacet
  facet normal -0.415200 0.211893 0.884709
    outer loop
      vertex 18.66667 23.00000 11.18219
      vertex 21.33333 23.00000 12.43367
      vertex 21.33333 25.55556 11.82160
    endloop
  endfacet
  facet normal -0.564005 0.409043 0.717343
    outer loop
      vertex 18.66667 23.00000 11.18219
      vertex 21.33333 25.55556 11.82160
      vertex 18.66667 25.55556 9.72496
    endloop
  endfacet
  facet normal 0.005255 -0.110391 0.993874
    outer loop
      vertex 21.33333 23.00000 12.43367
      vertex 24.00000 23.00000 12.41957
      vertex 24.00000 25.55556 12.70342
    endloop
  endfacet
  facet normal -0.306146 0.221734 0.925802
    outer loop
      vertex 21.33333 23.00000 12.43367
      vertex 24.00000 25.55556 12.70342
      vertex 21.33333 25.55556 11.82160
    endloop
  endfacet
  facet normal 0.094014 -0.332390 0.938445
    outer loop
      vertex 24.00000 23.00000 12.41957
      vertex 26.66667 23.00000 12.15242
      vertex 26.66667 25.55556 13.05758
    endloop
  endfacet
  facet normal -0.130863 -0.109443 0.985341
    outer loop
      vertex 24.00000 23.00000 12.41957
      vertex 26.66667 25.55556 13.05758
      vertex 24.00000 25.55556 12.70342
    endloop
  endfacet
  facet normal 0.493510 -0.283039 0.822397
    outer loop
      vertex 26.66667 23.00000 12.15242
      vertex 29.33333 23.00000 10.55219
      vertex 29.33333 25.55556 11.43172
    endloop
  endfacet
  facet normal 0.498285 -0.289469 0.817264
    outer loop
      vertex 26.66667 23.00000 12.15242
      vertex 29.33333 25.55556 11.43172
      vertex 26.66667 25.55556 13.05758
    endloop
  endfacet
  facet normal 0.513629 -0.316506 0.797502
    outer loop
      vertex 29.33333 23.00000 10.55219
      vertex 32.00000 23.00000 8.83473
      vertex 32.00000 25.55556 9.84896
    endloop
  endfacet
  facet normal 0.489417 -0.283791 0.824581
    outer loop
      vertex 29.33333 23.00000 10.55219
      vertex 32.00000 25.55556 9.84896
      vertex 29.33333 25.55556 11.43172
    endloop
  endfacet
  facet normal 0.123762 -0.143846 0.981831
    outer loop
      vertex 32.00000 23.00000 8.83473
      vertex 34.66667 23.00000 8.49859
      vertex 34.66667 25.55556 8.87300
    endloop
  endfacet
  facet normal 0.322050 -0.349230 0.879956
    outer loop
      vertex 32.00000 23.00000 8.83473
      vertex 34.66667 25.55556 8.87300
      vertex 32.00000 25.55556 9.84896
    endloop
  endfacet
  facet normal -0.153750 0.029608 0.987666
    outer loop
      vertex 34.66667 23.00000 8.49859
      vertex 37.33333 23.00000 8.91371
      vertex 37.33333 25.55556 8.83710
    endloop
  endfacet
  facet normal 0.013319 -0.144948 0.989350
    outer loop
      vertex 34.66667 23.00000 8.49859
      vertex 37.33333 25.55556 8.83710
      vertex 34.66667 25.55556 8.87300
    endloop
  endfacet
  facet normal 0.092177 0.093845 0.991310
    outer loop
      vertex 37.33333 23.00000 8.91371
      vertex 40.00000 23.00000 8.66575
      vertex 40.00000 25.55556 8.42382
    endloop
  endfacet
  facet normal 0.153084 0.029611 0.987769
    outer loop
      vertex 37.33333 23.00000 8.91371
      vertex 40.00000 25.55556 8.42382
      vertex 37.33333 25.55556 8.83710
    endloop
  endfacet
  facet normal 0.091921 0.044263 0.994782
    outer loop
      vertex 40.00000 23.00000 8.66575
      vertex 42.66667 23.00000 8.41934
      vertex 42.66667 25.55556 8.30563
    endloop
  endfacet
  facet normal 0.044081 0.094155 0.994581
    outer loop
      vertex 40.00000 23.00000 8.66575
      vertex 42.66667 25.55556 8.30563
      vertex 40.00000 25.55556 8.42382
    endloop
  endfacet
  facet normal -0.347368 0.026856 0.937344
    outer loop
      vertex 42.66667 23.00000 8.41934
      vertex 45.33333 23.00000 9.40757
      vertex 45.33333 25.55556 9.33435
    endloop
  endfacet
  facet normal -0.359608 0.041478 0.932181
    outer loop
      vertex 42.66667 23.00000 8.41934
      vertex 45.33333 25.55556 9.33435
      vertex 42.66667 25.55556 8.30563
    endloop
  endfacet
  facet normal -0.124273 0.043162 0.991309
    outer loop
      vertex 45.33333 23.00000 9.40757
      vertex 48.00000 23.00000 9.74187
      vertex 48.00000 25.55556 9.63060
    endloop
  endfacet
  facet normal -0.110370 0.028465 0.993483
    outer loop
      vertex 45.33333 23.00000 9.40757
      vertex 48.00000 25.55556 9.63060
      vertex 45.33333 25.55556 9.33435
    endloop
  endfacet
  facet normal -0.206294 0.273112 0.939602
    outer loop
      vertex 48.00000 23.00000 9.74187
      vertex 50.66667 23.00000 10.32735
      vertex 50.66667 25.55556 9.58453
    endloop
  endfacet
  facet normal 0.017257 0.043493 0.998905
    outer loop
      vertex 48.00000 23.00000 9.74187
      vertex 50.66667 25.55556 9.58453
      vertex 48.00000 25.55556 9.63060
    endloop
  endfacet
  facet normal -0.215839 0.246521 0.944797
    outer loop
      vertex 50.66667 23.00000 10.32735
      vertex 53.33333 23.00000 10.93655
      vertex 53.33333 25.55556 10.26974
    endloop
  endfacet
  facet normal -0.239558 0.270989 0.932297
    outer loop
      vertex 50.66667 23.00000 10.32735
      vertex 53.33333 25.55556 10.26974
      vertex 50.66667 25.55556 9.58453
    endloop
  endfacet
  facet normal -0.445299 0.171698 0.878765
    outer loop
      vertex 53.33333 23.00000 10.93655
      vertex 56.00000 23.00000 12.28784
      vertex 56.00000 25.55556 11.78852
    endloop
  endfacet
  facet normal -0.482652 0.221118 0.847439
    outer loop
      vertex 53.33333 23.00000 10.93655
      vertex 56.00000 25.55556 11.78852
      vertex 53.33333 25.55556 10.26974
    endloop
  endfacet
  facet normal -0.114784 0.152428 0.981626
    outer loop
      vertex 56.00000 23.00000 12.28784
      vertex 58.66667 23.00000 12.59966
      vertex 58.66667 25.55556 12.20283
    endloop
  endfacet
  facet normal -0.150740 0.189569 0.970227
    outer loop
      vertex 56.00000 23.00000 12.28784
      vertex 58.66667 25.55556 12.20283
      vertex 56.00000 25.55556 11.78852
    endloop
  endfacet
  facet normal 0.185389 -0.119635 0.975356
    outer loop
      vertex 58.66667 23.00000 12.59966
      vertex 61.33333 23.00000 12.09280
      vertex 61.33333 25.55556 12.40626
    endloop
  endfacet
  facet normal -0.075170 0.153008 0.985362
    outer loop
      vertex 58.66667 23.00000 12.59966
      vertex 61.33333 25.55556 12.40626
      vertex 58.66667 25.55556 12.20283
    endloop
  endfacet
  facet normal 0.635371 -0.342942 0.691878
    outer loop
      vertex 61.33333 23.00000 12.09280
      vertex 64.00000 23.00000 9.64392
      vertex 64.00000 25.55556 10.91063
    endloop
  endfacet
  facet normal 0.486399 -0.106374 0.867237
    outer loop
      vertex 61.33333 23.00000 12.09280
      vertex 64.00000 25.55556 10.91063
      vertex 61.33333 25.55556 12.40626
    endloop
  endfacet
  facet normal 0.313515 -0.451309 0.835481
    outer loop
      vertex 64.00000 23.00000 9.64392
      vertex 66.66667 23.00000 8.64325
      vertex 66.66667 25.55556 10.02371
    endloop
  endfacet
  facet normal 0.285586 -0.425610 0.858660
    outer loop
      vertex 64.00000 23.00000 9.64392
      vertex 66.66667 25.55556 10.02371
      vertex 64.00000 25.55556 10.91063
    endloop
  endfacet
  facet normal 0.275787 -0.233233 0.932493
    outer loop
      vertex 66.66667 23.00000 8.64325
      vertex 69.33333 23.00000 7.85458
      vertex 69.33333 25.55556 8.49377
    endloop
  endfacet
  facet normal 0.450631 -0.424279 0.785442
    outer loop
      vertex 66.66667 23.00000 8.64325
      vertex 69.33333 25.55556 8.49377
      vertex 66.66667 25.55556 10.02371
    endloop
  endfacet
  facet normal 0.243203 0.033703 0.969390
    outer loop
      vertex 69.33333 23.00000 7.85458
      vertex 72.00000 23.00000 7.18556
      vertex 72.00000 25.55556 7.09671
    endloop
  endfacet
  facet normal 0.453081 -0.216309 0.864828
    outer loop
      vertex 69.33333 23.00000 7.85458
      vertex 72.00000 25.55556 7.09671
      vertex 69.33333 25.55556 8.49377
    endloop
  endfacet
  facet normal -0.112132 0.346206 0.931433
    outer loop
      vertex 72.00000 23.00000 7.18556
      vertex 74.66667 23.00000 7.50659
      vertex 74.66667 25.55556 6.55671
    endloop
  endfacet
  facet normal 0.198356 0.034056 0.979538
    outer loop
      vertex 72.00000 23.00000 7.18556
      vertex 74.66667 25.55556 6.55671
      vertex 72.00000 25.55556 7.09671
    endloop
  endfacet
  facet normal -0.623317 0.266858 0.735026
    outer loop
      vertex 74.66667 23.00000 7.50659
      vertex 77.33333 23.00000 9.76797
      vertex 77.33333 25.55556 8.84015
    endloop
  endfacet
  facet normal -0.625950 0.271707 0.731001
    outer loop
      vertex 74.66667 23.00000 7.50659
      vertex 77.33333 25.55556 8.84015
      vertex 74.66667 25.55556 6.55671
    endloop
  endfacet
  facet normal -0.409815 0.273878 0.870082
    outer loop
      vertex 77.33333 23.00000 9.76797
      vertex 80.00000 23.00000 11.02399
      vertex 80.00000 25.55556 10.21957
    endloop
  endfacet
  facet normal -0.437278 0.306908 0.845338
    outer loop
      vertex 77.33333 23.00000 9.76797
      vertex 80.00000 25.55556 10.21957
      vertex 77.33333 25.55556 8.84015
    endloop
  endfacet
  facet normal -0.232693 0.207189 0.950225
    outer loop
      vertex 80.00000 23.00000 11.02399
      vertex 82.66667 23.00000 11.67701
      vertex 82.66667 25.55556 11.11979
    endloop
  endfacet
  facet normal -0.306508 0.285798 0.907950
    outer loop
      vertex 80.00000 23.00000 11.02399
      vertex 82.66667 25.55556 11.11979
      vertex 80.00000 25.55556 10.21957
    endloop
  endfacet
  facet normal 0.141419 -0.042139 0.989053
    outer loop
      vertex 82.66667 23.00000 11.67701
      vertex 85.33333 23.00000 11.29572
      vertex 85.33333 25.55556 11.40460
    endloop
  endfacet
  facet normal -0.103789 0.211886 0.971768
    outer loop
      vertex 82.66667 23.00000 11.67701
      vertex 85.33333 25.55556 11.40460
      vertex 82.66667 25.55556 11.11979
    endloop
  endfacet
  facet normal 0.048880 -0.200356 0.978503
    outer loop
      vertex 85.33333 23.00000 11.29572
      vertex 88.00000 23.00000 11.16251
      vertex 88.00000 25.55556 11.68578
    endloop
  endfacet
  facet normal -0.104767 -0.042332 0.993595
    outer loop
      vertex 85.33333 23.00000 11.29572
      vertex 88.00000 25.55556 11.68578
      vertex 85.33333 25.55556 11.40460
    endloop
  endfacet
  facet normal -0.109924 0.023361 0.993665
    outer loop
      vertex 88.00000 23.00000 11.16251
      vertex 90.66667 23.00000 11.45751
      vertex 90.66667 25.55556 11.39743
    endloop
  endfacet
  facet normal 0.105344 -0.199479 0.974223
    outer loop
      vertex 88.00000 23.00000 11.16251
      vertex 90.66667 25.55556 11.39743
      vertex 88.00000 25.55556 11.68578
    endloop
  endfacet
  facet normal 0.210940 0.021331 0.977266
    outer loop
      vertex 90.66667 23.00000 11.45751
      vertex 93.33333 23.00000 10.88192
      vertex 93.33333 25.55556 10.82614
    endloop
  endfacet
  facet normal 0.209426 0.022982 0.977554
    outer loop
      vertex 90.66667 23.00000 11.45751
      vertex 93.33333 25.55556 10.82614
      vertex 90.66667 25.55556 11.39743
    endloop
  endfacet
  facet normal 0.251175 -0.071139 0.965324
    outer loop
      vertex 93.33333 23.00000 10.88192
      vertex 96.00000 23.00000 10.18806
      vertex 96.00000 25.55556 10.37639
    endloop
  endfacet
  facet normal 0.166269 0.021518 0.985846
    outer loop
      vertex 93.33333 23.00000 10.88192
      vertex 96.00000 25.55556 10.37639
      vertex 93.33333 25.55556 10.82614
    endloop
  endfacet
  facet normal 0.089466 -0.141751 0.985851
    outer loop
      vertex 0.00000 25.55556 10.37639
      vertex 2.66667 25.55556 10.13439
      vertex 2.66667 28.11111 10.50184
    endloop
  endfacet
  facet normal 0.002225 -0.051346 0.998678
    outer loop
      vertex 0.00000 25.55556 10.37639
      vertex 2.66667 28.11111 10.50184
      vertex 0.00000 28.11111 10.50778
    endloop
  endfacet
  facet normal 0.038486 -0.139499 0.989474
    outer loop
      vertex 2.66667 25.55556 10.13439
      vertex 5.33333 25.55556 10.03067
      vertex 5.33333 28.11111 10.39096
    endloop
  endfacet
  facet normal 0.041122 -0.142201 0.988983
    outer loop
      vertex 2.66667 25.55556 10.13439
      vertex 5.33333 28.11111 10.39096
      vertex 2.66667 28.11111 10.50184
    endloop
  endfacet
  facet normal 0.568321 -0.263451 0.779490
    outer loop
      vertex 5.33333 25.55556 10.03067
      vertex 8.00000 25.55556 8.08642
      vertex 8.00000 28.11111 8.95014
    endloop
  endfacet
  facet normal 0.471743 -0.123093 0.873102
    outer loop
      vertex 5.33333 25.55556 10.03067
      vertex 8.00000 28.11111 8.95014
      vertex 5.33333 28.11111 10.39096
    endloop
  endfacet
  facet normal 0.293970 -0.250430 0.922424
    outer loop
      vertex 8.00000 25.55556 8.08642
      vertex 10.66667 25.55556 7.23657
      vertex 10.66667 28.11111 7.93038
    endloop
  endfacet
  facet normal 0.340614 -0.301039 0.890706
    outer loop
      vertex 8.00000 25.55556 8.08642
      vertex 10.66667 28.11111 7.93038
      vertex 8.00000 28.11111 8.95014
    endloop
  endfacet
  facet normal -0.119939 -0.080234 0.989534
    outer loop
      vertex 10.66667 25.55556 7.23657
      vertex 13.33333 25.55556 7.55979
      vertex 13.33333 28.11111 7.76700
    endloop
  endfacet
  facet normal 0.059024 -0.261550 0.963383
    outer loop
      vertex 10.66667 25.55556 7.23657
      vertex 13.33333 28.11111 7.76700
      vertex 10.66667 28.11111 7.93038
    endloop
  endfacet
  facet normal -0.471445 0.243634 0.847574
    outer loop
      vertex 13.33333 25.55556 7.55979
      vertex 16.00000 25.55556 9.04307
      vertex 16.00000 28.11111 8.30848
    endloop
  endfacet
  facet normal -0.198369 -0.079211 0.976921
    outer loop
      vertex 13.33333 25.55556 7.55979
      vertex 16.00000 28.11111 8.30848
      vertex 13.33333 28.11111 7.76700
    endloop
  endfacet
  facet normal -0.221679 0.446438 0.866921
    outer loop
      vertex 16.00000 25.55556 9.04307
      vertex 18.66667 25.55556 9.72496
      vertex 18.66667 28.11111 8.40893
    endloop
  endfacet
  facet normal -0.036179 0.276081 0.960453
    outer loop
      vertex 16.00000 25.55556 9.04307
      vertex 18.66667 28.11111 8.40893
      vertex 16.00000 28.11111 8.30848
    endloop
  endfacet
  facet normal -0.584258 0.326255 0.743102
    outer loop
      vertex 18.66667 25.55556 9.72496
      vertex 21.33333 25.55556 11.82160
      vertex 21.33333 28.11111 10.69960
    endloop
  endfacet
  facet normal -0.606940 0.363858 0.706563
    outer loop
      vertex 18.66667 25.55556 9.72496
      vertex 21.33333 28.11111 10.69960
      vertex 18.66667 28.11111 8.40893
    endloop
  endfacet
  facet normal -0.311422 0.126927 0.941757
    outer loop
      vertex 21.33333 25.55556 11.82160
      vertex 24.00000 25.55556 12.70342
      vertex 24.00000 28.11111 12.35899
    endloop
  endfacet
  facet normal -0.495055 0.349287 0.795562
    outer loop
      vertex 21.33333 25.55556 11.82160
      vertex 24.00000 28.11111 12.35899
      vertex 21.33333 28.11111 10.69960
    endloop
  endfacet
  facet normal -0.130467 -0.133976 0.982359
    outer loop
      vertex 24.00000 25.55556 12.70342
      vertex 26.66667 25.55556 13.05758
      vertex 26.66667 28.11111 13.40611
    endloop
  endfacet
  facet normal -0.362658 0.124476 0.923572
    outer loop
      vertex 24.00000 25.55556 12.70342
      vertex 26.66667 28.11111 13.40611
      vertex 24.00000 28.11111 12.35899
    endloop
  endfacet
  facet normal 0.506992 -0.226916 0.831545
    outer loop
      vertex 26.66667 25.55556 13.05758
      vertex 29.33333 25.55556 11.43172
      vertex 29.33333 28.11111 12.12909
    endloop
  endfacet
  facet normal 0.428682 -0.122085 0.895169
    outer loop
      vertex 26.66667 25.55556 13.05758
      vertex 29.33333 28.11111 12.12909
      vertex 26.66667 28.11111 13.40611
    endloop
  endfacet
  facet normal 0.465485 -0.410195 0.784260
    outer loop
      vertex 29.33333 25.55556 11.43172
      vertex 32.00000 25.55556 9.84896
      vertex 32.00000 28.11111 11.18560
    endloop
  endfacet
  facet normal 0.323029 -0.249145 0.913006
    outer loop
      vertex 29.33333 25.55556 11.43172
      vertex 32.00000 28.11111 11.18560
      vertex 29.33333 28.11111 12.12909
    endloop
  endfacet
  facet normal 0.329075 -0.288507 0.899151
    outer loop
      vertex 32.00000 25.55556 9.84896
      vertex 34.66667 25.55556 8.87300
      vertex 34.66667 28.11111 9.69299
    endloop
  endfacet
  facet normal 0.444332 -0.415203 0.793836
    outer loop
      vertex 32.00000 25.55556 9.84896
      vertex 34.66667 28.11111 9.69299
      vertex 32.00000 28.11111 11.18560
    endloop
  endfacet
  facet normal 0.013456 -0.028934 0.999491
    outer loop
      vertex 34.66667 25.55556 8.87300
      vertex 37.33333 25.55556 8.83710
      vertex 37.33333 28.11111 8.91108
    endloop
  endfacet
  facet normal 0.268912 -0.294270 0.917110
    outer loop
      vertex 34.66667 25.55556 8.87300
      vertex 37.33333 28.11111 8.91108
      vertex 34.66667 28.11111 9.69299
    endloop
  endfacet
  facet normal 0.152184 0.112231 0.981959
    outer loop
      vertex 37.33333 25.55556 8.83710
      vertex 40.00000 25.55556 8.42382
      vertex 40.00000 28.11111 8.13174
    endloop
  endfacet
  facet normal 0.280410 -0.027776 0.959478
    outer loop
      vertex 37.33333 25.55556 8.83710
      vertex 40.00000 28.11111 8.13174
      vertex 37.33333 28.11111 8.91108
    endloop
  endfacet
  facet normal 0.044124 0.083296 0.995547
    outer loop
      vertex 40.00000 25.55556 8.42382
      vertex 42.66667 25.55556 8.30563
      vertex 42.66667 28.11111 8.09181
    endloop
  endfacet
  facet normal 0.014875 0.113541 0.993422
    outer loop
      vertex 40.00000 25.55556 8.42382
      vertex 42.66667 28.11111 8.09181
      vertex 40.00000 28.11111 8.13174
    endloop
  endfacet
  facet normal -0.357597 0.113388 0.926967
    outer loop
      vertex 42.66667 25.55556 8.30563
      vertex 45.33333 25.55556 9.33435
      vertex 45.33333 28.11111 9.02175
    endloop
  endfacet
  facet normal -0.328258 0.078757 0.941299
    outer loop
      vertex 42.66667 25.55556 8.30563
      vertex 45.33333 28.11111 9.02175
      vertex 42.66667 28.11111 8.09181
    endloop
  endfacet
  facet normal -0.110409 0.009855 0.993837
    outer loop
      vertex 45.33333 25.55556 9.33435
      vertex 48.00000 25.55556 9.63060
      vertex 48.00000 28.11111 9.60526
    endloop
  endfacet
  facet normal -0.212248 0.118651 0.969986
    outer loop
      vertex 45.33333 25.55556 9.33435
      vertex 48.00000 28.11111 9.60526
      vertex 45.33333 28.11111 9.02175
    endloop
  endfacet
  facet normal 0.016998 0.177784 0.983923
    outer loop
      vertex 48.00000 25.55556 9.63060
      vertex 50.66667 25.55556 9.58453
      vertex 50.66667 28.11111 9.12277
    endloop
  endfacet
  facet normal 0.178034 0.009757 0.983976
    outer loop
      vertex 48.00000 25.55556 9.63060
      vertex 50.66667 28.11111 9.12277
      vertex 48.00000 28.11111 9.60526
    endloop
  endfacet
  facet normal -0.245091 0.173594 0.953832
    outer loop
      vertex 50.66667 25.55556 9.58453
      vertex 53.33333 25.55556 10.26974
      vertex 53.33333 28.11111 9.80464
    endloop
  endfacet
  facet normal -0.244021 0.172435 0.954317
    outer loop
      vertex 50.66667 25.55556 9.58453
      vertex 53.33333 28.11111 9.80464
      vertex 50.66667 28.11111 9.12277
    endloop
  endfacet
  facet normal -0.485780 0.191122 0.852931
    outer loop
      vertex 53.33333 25.55556 10.26974
      vertex 56.00000 25.55556 11.78852
      vertex 56.00000 28.11111 11.21588
    endloop
  endfacet
  facet normal -0.461815 0.158817 0.872642
    outer loop
      vertex 53.33333 25.55556 10.26974
      vertex 56.00000 28.11111 11.21588
      vertex 53.33333 28.11111 9.80464
    endloop
  endfacet
  facet normal -0.147307 0.281692 0.948130
    outer loop
      vertex 56.00000 25.55556 11.78852
      vertex 58.66667 25.55556 12.20283
      vertex 58.66667 28.11111 11.44357
    endloop
  endfacet
  facet normal -0.083030 0.217900 0.972433
    outer loop
      vertex 56.00000 25.55556 11.78852
      vertex 58.66667 28.11111 11.44357
      vertex 56.00000 28.11111 11.21588
    endloop
  endfacet
  facet normal -0.075567 0.114304 0.990568
    outer loop
      vertex 58.66667 25.55556 12.20283
      vertex 61.33333 25.55556 12.40626
      vertex 61.33333 28.11111 12.11137
    endloop
  endfacet
  facet normal -0.233423 0.276931 0.932107
    outer loop
      vertex 58.66667 25.55556 12.20283
      vertex 61.33333 28.11111 12.11137
      vertex 58.66667 28.11111 11.44357
    endloop
  endfacet
  facet normal 0.468671 -0.286482 0.835629
    outer loop
      vertex 61.33333 25.55556 12.40626
      vertex 64.00000 25.55556 10.91063
      vertex 64.00000 28.11111 11.78676
    endloop
  endfacet
  facet normal 0.120052 0.113802 0.986223
    outer loop
      vertex 61.33333 25.55556 12.40626
      vertex 64.00000 28.11111 11.78676
      vertex 61.33333 28.11111 12.11137
    endloop
  endfacet
  facet normal 0.281275 -0.453515 0.845700
    outer loop
      vertex 64.00000 25.55556 10.91063
      vertex 66.66667 25.55556 10.02371
      vertex 66.66667 28.11111 11.39415
    endloop
  endfacet
  facet normal 0.137940 -0.321205 0.936910
    outer loop
      vertex 64.00000 25.55556 10.91063
      vertex 66.66667 28.11111 11.39415
      vertex 64.00000 28.11111 11.78676
    endloop
  endfacet
  facet normal 0.471448 -0.320160 0.821726
    outer loop
      vertex 66.66667 25.55556 10.02371
      vertex 69.33333 25.55556 8.49377
      vertex 69.33333 28.11111 9.48946
    endloop
  endfacet
  facet normal 0.532712 -0.399956 0.745824
    outer loop
      vertex 66.66667 25.55556 10.02371
      vertex 69.33333 28.11111 9.48946
      vertex 66.66667 28.11111 11.39415
    endloop
  endfacet
  facet normal 0.453288 -0.214285 0.865224
    outer loop
      vertex 69.33333 25.55556 8.49377
      vertex 72.00000 25.55556 7.09671
      vertex 72.00000 28.11111 7.72963
    endloop
  endfacet
  facet normal 0.523805 -0.309249 0.793721
    outer loop
      vertex 69.33333 25.55556 8.49377
      vertex 72.00000 28.11111 7.72963
      vertex 69.33333 28.11111 9.48946
    endloop
  endfacet
  facet normal 0.197602 0.093501 0.975813
    outer loop
      vertex 72.00000 25.55556 7.09671
      vertex 74.66667 25.55556 6.55671
      vertex 74.66667 28.11111 6.31184
    endloop
  endfacet
  facet normal 0.458607 -0.213630 0.862578
    outer loop
      vertex 72.00000 25.55556 7.09671
      vertex 74.66667 28.11111 6.31184
      vertex 72.00000 28.11111 7.72963
    endloop
  endfacet
  facet normal -0.632077 0.235807 0.738156
    outer loop
      vertex 74.66667 25.55556 6.55671
      vertex 77.33333 25.55556 8.84015
      vertex 77.33333 28.11111 8.02377
    endloop
  endfacet
  facet normal -0.538485 0.080372 0.838793
    outer loop
      vertex 74.66667 25.55556 6.55671
      vertex 77.33333 28.11111 8.02377
      vertex 74.66667 28.11111 6.31184
    endloop
  endfacet
  facet normal -0.428740 0.359470 0.828832
    outer loop
      vertex 77.33333 25.55556 8.84015
      vertex 80.00000 25.55556 10.21957
      vertex 80.00000 28.11111 9.11121
    endloop
  endfacet
  facet normal -0.362091 0.283654 0.887936
    outer loop
      vertex 77.33333 25.55556 8.84015
      vertex 80.00000 28.11111 9.11121
      vertex 77.33333 28.11111 8.02377
    endloop
  endfacet
  facet normal -0.301642 0.332575 0.893536
    outer loop
      vertex 80.00000 25.55556 10.21957
      vertex 82.66667 25.55556 11.11979
      vertex 82.66667 28.11111 10.16861
    endloop
  endfacet
  facet normal -0.341865 0.373922 0.862154
    outer loop
      vertex 80.00000 25.55556 10.21957
      vertex 82.66667 28.11111 10.16861
      vertex 80.00000 28.11111 9.11121
    endloop
  endfacet
  facet normal -0.105976 0.064911 0.992248
    outer loop
      vertex 82.66667 25.55556 11.11979
      vertex 85.33333 25.55556 11.40460
      vertex 85.33333 28.11111 11.23742
    endloop
  endfacet
  facet normal -0.351640 0.326546 0.877335
    outer loop
      vertex 82.66667 25.55556 11.11979
      vertex 85.33333 28.11111 11.23742
      vertex 82.66667 28.11111 10.16861
    endloop
  endfacet
  facet normal -0.102460 -0.212748 0.971720
    outer loop
      vertex 85.33333 25.55556 11.40460
      vertex 88.00000 25.55556 11.68578
      vertex 88.00000 28.11111 12.24529
    endloop
  endfacet
  facet normal -0.352882 0.061079 0.933672
    outer loop
      vertex 85.33333 25.55556 11.40460
      vertex 88.00000 28.11111 12.24529
      vertex 85.33333 28.11111 11.23742
    endloop
  endfacet
  facet normal 0.106938 -0.102490 0.988969
    outer loop
      vertex 88.00000 25.55556 11.68578
      vertex 90.66667 25.55556 11.39743
      vertex 90.66667 28.11111 11.66227
    endloop
  endfacet
  facet normal 0.208863 -0.209156 0.955317
    outer loop
      vertex 88.00000 25.55556 11.68578
      vertex 90.66667 28.11111 11.66227
      vertex 88.00000 28.11111 12.24529
    endloop
  endfacet
  facet normal 0.209372 -0.032185 0.977306
    outer loop
      vertex 90.66667 25.55556 11.39743
      vertex 93.33333 25.55556 10.82614
      vertex 93.33333 28.11111 10.91030
    endloop
  endfacet
  facet normal 0.270065 -0.099251 0.957713
    outer loop
      vertex 90.66667 25.55556 11.39743
      vertex 93.33333 28.11111 10.91030
      vertex 90.66667 28.11111 11.66227
    endloop
  endfacet
  facet normal 0.166094 -0.050633 0.984809
    outer loop
      vertex 93.33333 25.55556 10.82614
      vertex 96.00000 25.55556 10.37639
      vertex 96.00000 28.11111 10.50778
    endloop
  endfacet
  facet normal 0.149175 -0.032546 0.988275
    outer loop
      vertex 93.33333 25.55556 10.82614
      vertex 96.00000 28.11111 10.50778
      vertex 93.33333 28.11111 10.91030
    endloop
  endfacet
  facet normal 0.002214 -0.109912 0.993939
    outer loop
      vertex 0.00000 28.11111 10.50778
      vertex 2.66667 28.11111 10.50184
      vertex 2.66667 30.66667 10.78444
    endloop
  endfacet
  facet normal -0.000168 -0.107456 0.994210
    outer loop
      vertex 0.00000 28.11111 10.50778
      vertex 2.66667 30.66667 10.78444
      vertex 0.00000 30.66667 10.78399
    endloop
  endfacet
  facet normal 0.041544 0.003284 0.999131
    outer loop
      vertex 2.66667 28.11111 10.50184
      vertex 5.33333 28.11111 10.39096
      vertex 5.33333 30.66667 10.38256
    endloop
  endfacet
  facet normal 0.148140 -0.108700 0.982975
    outer loop
      vertex 2.66667 28.11111 10.50184
      vertex 5.33333 30.66667 10.38256
      vertex 2.66667 30.66667 10.78444
    endloop
  endfacet
  facet normal 0.465247 -0.205151 0.861080
    outer loop
      vertex 5.33333 28.11111 10.39096
      vertex 8.00000 28.11111 8.95014
      vertex 8.00000 30.66667 9.55900
    endloop
  endfacet
  facet normal 0.295081 0.003141 0.955467
    outer loop
      vertex 5.33333 28.11111 10.39096
      vertex 8.00000 30.66667 9.55900
      vertex 5.33333 30.66667 10.38256
    endloop
  endfacet
  facet normal 0.340668 -0.300566 0.890845
    outer loop
      vertex 8.00000 28.11111 8.95014
      vertex 10.66667 28.11111 7.93038
      vertex 10.66667 30.66667 8.79261
    endloop
  endfacet
  facet normal 0.269247 -0.223204 0.936849
    outer loop
      vertex 8.00000 28.11111 8.95014
      vertex 10.66667 30.66667 8.79261
      vertex 8.00000 30.66667 9.55900
    endloop
  endfacet
  facet normal 0.059680 -0.218134 0.974092
    outer loop
      vertex 10.66667 28.11111 7.93038
      vertex 13.33333 28.11111 7.76700
      vertex 13.33333 30.66667 8.33928
    endloop
  endfacet
  facet normal 0.159028 -0.315620 0.935465
    outer loop
      vertex 10.66667 28.11111 7.93038
      vertex 13.33333 30.66667 8.33928
      vertex 10.66667 30.66667 8.79261
    endloop
  endfacet
  facet normal -0.198235 0.087249 0.976264
    outer loop
      vertex 13.33333 28.11111 7.76700
      vertex 16.00000 28.11111 8.30848
      vertex 16.00000 30.66667 8.08009
    endloop
  endfacet
  facet normal 0.094423 -0.217547 0.971472
    outer loop
      vertex 13.33333 28.11111 7.76700
      vertex 16.00000 30.66667 8.08009
      vertex 13.33333 30.66667 8.33928
    endloop
  endfacet
  facet normal -0.035884 0.302060 0.952613
    outer loop
      vertex 16.00000 28.11111 8.30848
      vertex 18.66667 28.11111 8.40893
      vertex 18.66667 30.66667 7.59860
    endloop
  endfacet
  facet normal 0.177002 0.087610 0.980303
    outer loop
      vertex 16.00000 28.11111 8.30848
      vertex 18.66667 30.66667 7.59860
      vertex 16.00000 30.66667 8.08009
    endloop
  endfacet
  facet normal -0.607654 0.361041 0.707394
    outer loop
      vertex 18.66667 28.11111 8.40893
      vertex 21.33333 28.11111 10.69960
      vertex 21.33333 30.66667 9.39529
    endloop
  endfacet
  facet normal -0.540394 0.254320 0.802057
    outer loop
      vertex 18.66667 28.11111 8.40893
      vertex 21.33333 30.66667 9.39529
      vertex 18.66667 30.66667 7.59860
    endloop
  endfacet
  facet normal -0.504254 0.298443 0.810345
    outer loop
      vertex 21.33333 28.11111 10.69960
      vertex 24.00000 28.11111 12.35899
      vertex 24.00000 30.66667 11.41780
    endloop
  endfacet
  facet normal -0.559781 0.376696 0.738069
    outer loop
      vertex 21.33333 28.11111 10.69960
      vertex 24.00000 30.66667 11.41780
      vertex 21.33333 30.66667 9.39529
    endloop
  endfacet
  facet normal -0.360925 0.157740 0.919158
    outer loop
      vertex 24.00000 28.11111 12.35899
      vertex 26.66667 28.11111 13.40611
      vertex 26.66667 30.66667 12.96754
    endloop
  endfacet
  facet normal -0.478776 0.303413 0.823841
    outer loop
      vertex 24.00000 28.11111 12.35899
      vertex 26.66667 30.66667 12.96754
      vertex 24.00000 30.66667 11.41780
    endloop
  endfacet
  facet normal 0.430424 -0.082953 0.898807
    outer loop
      vertex 26.66667 28.11111 13.40611
      vertex 29.33333 28.11111 12.12909
      vertex 29.33333 30.66667 12.36495
    endloop
  endfacet
  facet normal 0.217390 0.165096 0.962021
    outer loop
      vertex 26.66667 28.11111 13.40611
      vertex 29.33333 30.66667 12.36495
      vertex 26.66667 30.66667 12.96754
    endloop
  endfacet
  facet normal 0.301866 -0.425371 0.853192
    outer loop
      vertex 29.33333 28.11111 12.12909
      vertex 32.00000 28.11111 11.18560
      vertex 32.00000 30.66667 12.45971
    endloop
  endfacet
  facet normal -0.035362 -0.091845 0.995145
    outer loop
      vertex 29.33333 28.11111 12.12909
      vertex 32.00000 30.66667 12.45971
      vertex 29.33333 30.66667 12.36495
    endloop
  endfacet
  facet normal 0.452477 -0.376528 0.808388
    outer loop
      vertex 32.00000 28.11111 11.18560
      vertex 34.66667 28.11111 9.69299
      vertex 34.66667 30.66667 10.88331
    endloop
  endfacet
  facet normal 0.467633 -0.394393 0.791058
    outer loop
      vertex 32.00000 28.11111 11.18560
      vertex 34.66667 30.66667 10.88331
      vertex 32.00000 30.66667 12.45971
    endloop
  endfacet
  facet normal 0.277402 -0.167367 0.946064
    outer loop
      vertex 34.66667 28.11111 9.69299
      vertex 37.33333 28.11111 8.91108
      vertex 37.33333 30.66667 9.36318
    endloop
  endfacet
  facet normal 0.459076 -0.375102 0.805325
    outer loop
      vertex 34.66667 28.11111 9.69299
      vertex 37.33333 30.66667 9.36318
      vertex 34.66667 30.66667 10.88331
    endloop
  endfacet
  facet normal 0.280331 0.036476 0.959210
    outer loop
      vertex 37.33333 28.11111 8.91108
      vertex 40.00000 28.11111 8.13174
      vertex 40.00000 30.66667 8.03456
    endloop
  endfacet
  facet normal 0.440460 -0.156395 0.884045
    outer loop
      vertex 37.33333 28.11111 8.91108
      vertex 40.00000 30.66667 8.03456
      vertex 37.33333 30.66667 9.36318
    endloop
  endfacet
  facet normal 0.014944 0.061102 0.998020
    outer loop
      vertex 40.00000 28.11111 8.13174
      vertex 42.66667 28.11111 8.09181
      vertex 42.66667 30.66667 7.93535
    endloop
  endfacet
  facet normal 0.037151 0.037973 0.998588
    outer loop
      vertex 40.00000 28.11111 8.13174
      vertex 42.66667 30.66667 7.93535
      vertex 40.00000 30.66667 8.03456
    endloop
  endfacet
  facet normal -0.323001 0.194356 0.926227
    outer loop
      vertex 42.66667 28.11111 8.09181
      vertex 45.33333 28.11111 9.02175
      vertex 45.33333 30.66667 8.48550
    endloop
  endfacet
  facet normal -0.201689 0.059853 0.977619
    outer loop
      vertex 42.66667 28.11111 8.09181
      vertex 45.33333 30.66667 8.48550
      vertex 42.66667 30.66667 7.93535
    endloop
  endfacet
  facet normal -0.213167 0.074342 0.974183
    outer loop
      vertex 45.33333 28.11111 9.02175
      vertex 48.00000 28.11111 9.60526
      vertex 48.00000 30.66667 9.41024
    endloop
  endfacet
  facet normal -0.321381 0.194469 0.926766
    outer loop
      vertex 45.33333 28.11111 9.02175
      vertex 48.00000 30.66667 9.41024
      vertex 45.33333 30.66667 8.48550
    endloop
  endfacet
  facet normal 0.176923 0.111977 0.977834
    outer loop
      vertex 48.00000 28.11111 9.60526
      vertex 50.66667 28.11111 9.12277
      vertex 50.66667 30.66667 8.83012
    endloop
  endfacet
  facet normal 0.211984 0.074361 0.974440
    outer loop
      vertex 48.00000 28.11111 9.60526
      vertex 50.66667 30.66667 8.83012
      vertex 48.00000 30.66667 9.41024
    endloop
  endfacet
  facet normal -0.247146 0.068713 0.966539
    outer loop
      vertex 50.66667 28.11111 9.12277
      vertex 53.33333 28.11111 9.80464
      vertex 53.33333 30.66667 9.62296
    endloop
  endfacet
  facet normal -0.283285 0.109111 0.952809
    outer loop
      vertex 50.66667 28.11111 9.12277
      vertex 53.33333 30.66667 9.62296
      vertex 50.66667 30.66667 8.83012
    endloop
  endfacet
  facet normal -0.462932 0.143175 0.874754
    outer loop
      vertex 53.33333 28.11111 9.80464
      vertex 56.00000 28.11111 11.21588
      vertex 56.00000 30.66667 10.79760
    endloop
  endfacet
  facet normal -0.402263 0.064923 0.913219
    outer loop
      vertex 53.33333 28.11111 9.80464
      vertex 56.00000 30.66667 10.79760
      vertex 53.33333 30.66667 9.62296
    endloop
  endfacet
  facet normal -0.082353 0.250904 0.964502
    outer loop
      vertex 56.00000 28.11111 11.21588
      vertex 58.66667 28.11111 11.44357
      vertex 58.66667 30.66667 10.77877
    endloop
  endfacet
  facet normal 0.006968 0.161521 0.986845
    outer loop
      vertex 56.00000 28.11111 11.21588
      vertex 58.66667 30.66667 10.77877
      vertex 56.00000 30.66667 10.79760
    endloop
  endfacet
  facet normal -0.235560 0.244351 0.940640
    outer loop
      vertex 58.66667 28.11111 11.44357
      vertex 61.33333 28.11111 12.11137
      vertex 61.33333 30.66667 11.44751
    endloop
  endfacet
  facet normal -0.235854 0.244657 0.940487
    outer loop
      vertex 58.66667 28.11111 11.44357
      vertex 61.33333 30.66667 11.44751
      vertex 58.66667 30.66667 10.77877
    endloop
  endfacet
  facet normal 0.120054 -0.113638 0.986242
    outer loop
      vertex 61.33333 28.11111 12.11137
      vertex 64.00000 28.11111 11.78676
      vertex 64.00000 30.66667 12.08122
    endloop
  endfacet
  facet normal -0.224154 0.245028 0.943248
    outer loop
      vertex 61.33333 28.11111 12.11137
      vertex 64.00000 30.66667 12.08122
      vertex 61.33333 30.66667 11.44751
    endloop
  endfacet
  facet normal 0.136208 -0.354341 0.925143
    outer loop
      vertex 64.00000 28.11111 11.78676
      vertex 66.66667 28.11111 11.39415
      vertex 66.66667 30.66667 12.37296
    endloop
  endfacet
  facet normal -0.108047 -0.113796 0.987611
    outer loop
      vertex 64.00000 28.11111 11.78676
      vertex 66.66667 30.66667 12.37296
      vertex 64.00000 30.66667 12.08122
    endloop
  endfacet
  facet normal 0.550003 -0.323339 0.770031
    outer loop
      vertex 66.66667 28.11111 11.39415
      vertex 69.33333 28.11111 9.48946
      vertex 69.33333 30.66667 10.56255
    endloop
  endfacet
  facet normal 0.535450 -0.302080 0.788696
    outer loop
      vertex 66.66667 28.11111 11.39415
      vertex 69.33333 30.66667 10.56255
      vertex 66.66667 30.66667 12.37296
    endloop
  endfacet
  facet normal 0.511882 -0.369237 0.775655
    outer loop
      vertex 69.33333 28.11111 9.48946
      vertex 72.00000 28.11111 7.72963
      vertex 72.00000 30.66667 8.94616
    endloop
  endfacet
  facet normal 0.487855 -0.337959 0.804848
    outer loop
      vertex 69.33333 28.11111 9.48946
      vertex 72.00000 30.66667 8.94616
      vertex 69.33333 30.66667 10.56255
    endloop
  endfacet
  facet normal 0.457278 -0.226193 0.860078
    outer loop
      vertex 72.00000 28.11111 7.72963
      vertex 74.66667 28.11111 6.31184
      vertex 74.66667 30.66667 6.98393
    endloop
  endfacet
  facet normal 0.553391 -0.358004 0.752058
    outer loop
      vertex 72.00000 28.11111 7.72963
      vertex 74.66667 30.66667 6.98393
      vertex 72.00000 30.66667 8.94616
    endloop
  endfacet
  facet normal -0.536501 0.117326 0.835704
    outer loop
      vertex 74.66667 28.11111 6.31184
      vertex 77.33333 28.11111 8.02377
      vertex 77.33333 30.66667 7.66499
    endloop
  endfacet
  facet normal -0.239793 -0.246922 0.938898
    outer loop
      vertex 74.66667 28.11111 6.31184
      vertex 77.33333 30.66667 7.66499
      vertex 74.66667 30.66667 6.98393
    endloop
  endfacet
  facet normal -0.348353 0.385888 0.854248
    outer loop
      vertex 77.33333 28.11111 8.02377
      vertex 80.00000 28.11111 9.11121
      vertex 80.00000 30.66667 7.95679
    endloop
  endfacet
  facet normal -0.107732 0.138219 0.984525
    outer loop
      vertex 77.33333 28.11111 8.02377
      vertex 80.00000 30.66667 7.95679
      vertex 77.33333 30.66667 7.66499
    endloop
  endfacet
  facet normal -0.338451 0.396122 0.853545
    outer loop
      vertex 80.00000 28.11111 9.11121
      vertex 82.66667 28.11111 10.16861
      vertex 82.66667 30.66667 8.98260
    endloop
  endfacet
  facet normal -0.330829 0.388493 0.860015
    outer loop
      vertex 80.00000 28.11111 9.11121
      vertex 82.66667 30.66667 8.98260
      vertex 80.00000 30.66667 7.95679
    endloop
  endfacet
  facet normal -0.362321 0.227015 0.903984
    outer loop
      vertex 82.66667 28.11111 10.16861
      vertex 85.33333 28.11111 11.23742
      vertex 85.33333 30.66667 10.59565
    endloop
  endfacet
  facet normal -0.481034 0.369061 0.795236
    outer loop
      vertex 82.66667 28.11111 10.16861
      vertex 85.33333 30.66667 10.59565
      vertex 82.66667 30.66667 8.98260
    endloop
  endfacet
  facet normal -0.352218 -0.086479 0.931914
    outer loop
      vertex 85.33333 28.11111 11.23742
      vertex 88.00000 28.11111 12.24529
      vertex 88.00000 30.66667 12.48244
    endloop
  endfacet
  facet normal -0.565822 0.200825 0.799697
    outer loop
      vertex 85.33333 28.11111 11.23742
      vertex 88.00000 30.66667 12.48244
      vertex 85.33333 30.66667 10.59565
    endloop
  endfacet
  facet normal 0.211297 -0.146044 0.966450
    outer loop
      vertex 88.00000 28.11111 12.24529
      vertex 90.66667 28.11111 11.66227
      vertex 90.66667 30.66667 12.04845
    endloop
  endfacet
  facet normal 0.159963 -0.091211 0.982900
    outer loop
      vertex 88.00000 28.11111 12.24529
      vertex 90.66667 30.66667 12.04845
      vertex 88.00000 30.66667 12.48244
    endloop
  endfacet
  facet normal 0.269703 -0.111820 0.956429
    outer loop
      vertex 90.66667 28.11111 11.66227
      vertex 93.33333 28.11111 10.91030
      vertex 93.33333 30.66667 11.20908
    endloop
  endfacet
  facet normal 0.297171 -0.142667 0.944106
    outer loop
      vertex 90.66667 28.11111 11.66227
      vertex 93.33333 30.66667 11.20908
      vertex 90.66667 30.66667 12.04845
    endloop
  endfacet
  facet normal 0.148409 -0.106266 0.983200
    outer loop
      vertex 93.33333 28.11111 10.91030
      vertex 96.00000 28.11111 10.50778
      vertex 96.00000 30.66667 10.78399
    endloop
  endfacet
  facet normal 0.156382 -0.114694 0.981015
    outer loop
      vertex 93.33333 28.11111 10.91030
      vertex 96.00000 30.66667 10.78399
      vertex 93.33333 30.66667 11.20908
    endloop
  endfacet
  facet normal -0.000167 -0.153964 0.988076
    outer loop
      vertex 0.00000 30.66667 10.78399
      vertex 2.66667 30.66667 10.78444
      vertex 2.66667 33.22222 11.18265
    endloop
  endfacet
  facet normal 0.033602 -0.188184 0.981559
    outer loop
      vertex 0.00000 30.66667 10.78399
      vertex 2.66667 33.22222 11.18265
      vertex 0.00000 33.22222 11.27394
    endloop
  endfacet
  facet normal 0.148707 0.065076 0.986738
    outer loop
      vertex 2.66667 30.66667 10.78444
      vertex 5.33333 30.66667 10.38256
      vertex 5.33333 33.22222 10.21402
    endloop
  endfacet
  facet normal 0.337808 -0.144913 0.929993
    outer loop
      vertex 2.66667 30.66667 10.78444
      vertex 5.33333 33.22222 10.21402
      vertex 2.66667 33.22222 11.18265
    endloop
  endfacet
  facet normal 0.294369 -0.069519 0.953160
    outer loop
      vertex 5.33333 30.66667 10.38256
      vertex 8.00000 30.66667 9.55900
      vertex 8.00000 33.22222 9.74539
    endloop
  endfacet
  facet normal 0.172720 0.064819 0.982836
    outer loop
      vertex 5.33333 30.66667 10.38256
      vertex 8.00000 33.22222 9.74539
      vertex 5.33333 33.22222 10.21402
    endloop
  endfacet
  facet normal 0.268158 -0.239765 0.933062
    outer loop
      vertex 8.00000 30.66667 9.55900
      vertex 10.66667 30.66667 8.79261
      vertex 10.66667 33.22222 9.44930
    endloop
  endfacet
  facet normal 0.110067 -0.072300 0.991291
    outer loop
      vertex 8.00000 30.66667 9.55900
      vertex 10.66667 33.22222 9.44930
      vertex 8.00000 33.22222 9.74539
    endloop
  endfacet
  facet normal 0.162594 -0.242453 0.956441
    outer loop
      vertex 10.66667 30.66667 8.79261
      vertex 13.33333 30.66667 8.33928
      vertex 13.33333 33.22222 8.98710
    endloop
  endfacet
  facet normal 0.165555 -0.245446 0.955169
    outer loop
      vertex 10.66667 30.66667 8.79261
      vertex 13.33333 33.22222 8.98710
      vertex 10.66667 33.22222 9.44930
    endloop
  endfacet
  facet normal 0.096511 -0.068815 0.992950
    outer loop
      vertex 13.33333 30.66667 8.33928
      vertex 16.00000 30.66667 8.08009
      vertex 16.00000 33.22222 8.25720
    endloop
  endfacet
  facet normal 0.256447 -0.237506 0.936924
    outer loop
      vertex 13.33333 30.66667 8.33928
      vertex 16.00000 33.22222 8.25720
      vertex 13.33333 33.22222 8.98710
    endloop
  endfacet
  facet normal 0.177358 0.060692 0.982273
    outer loop
      vertex 16.00000 30.66667 8.08009
      vertex 18.66667 30.66667 7.59860
      vertex 18.66667 33.22222 7.44070
    endloop
  endfacet
  facet normal 0.292130 -0.066122 0.954090
    outer loop
      vertex 16.00000 30.66667 8.08009
      vertex 18.66667 33.22222 7.44070
      vertex 16.00000 33.22222 8.25720
    endloop
  endfacet
  facet normal -0.529371 0.320074 0.785696
    outer loop
      vertex 18.66667 30.66667 7.59860
      vertex 21.33333 30.66667 9.39529
      vertex 21.33333 33.22222 8.35422
    endloop
  endfacet
  facet normal -0.323530 0.058353 0.944417
    outer loop
      vertex 18.66667 30.66667 7.59860
      vertex 21.33333 33.22222 8.35422
      vertex 18.66667 33.22222 7.44070
    endloop
  endfacet
  facet normal -0.564205 0.358166 0.743902
    outer loop
      vertex 21.33333 30.66667 9.39529
      vertex 24.00000 30.66667 11.41780
      vertex 24.00000 33.22222 10.18738
    endloop
  endfacet
  facet normal -0.537038 0.318251 0.781221
    outer loop
      vertex 21.33333 30.66667 9.39529
      vertex 24.00000 33.22222 10.18738
      vertex 21.33333 33.22222 8.35422
    endloop
  endfacet
  facet normal -0.471470 0.345774 0.811268
    outer loop
      vertex 24.00000 30.66667 11.41780
      vertex 26.66667 30.66667 12.96754
      vertex 26.66667 33.22222 11.87833
    endloop
  endfacet
  facet normal -0.496076 0.376666 0.782324
    outer loop
      vertex 24.00000 30.66667 11.41780
      vertex 26.66667 33.22222 11.87833
      vertex 24.00000 33.22222 10.18738
    endloop
  endfacet
  facet normal 0.218646 0.126425 0.967580
    outer loop
      vertex 26.66667 30.66667 12.96754
      vertex 29.33333 30.66667 12.36495
      vertex 29.33333 33.22222 12.03104
    endloop
  endfacet
  facet normal -0.052608 0.391543 0.918655
    outer loop
      vertex 26.66667 30.66667 12.96754
      vertex 29.33333 33.22222 12.03104
      vertex 26.66667 33.22222 11.87833
    endloop
  endfacet
  facet normal -0.034026 -0.286255 0.957549
    outer loop
      vertex 29.33333 30.66667 12.36495
      vertex 32.00000 30.66667 12.45971
      vertex 32.00000 33.22222 13.22368
    endloop
  endfacet
  facet normal -0.405394 0.118436 0.906437
    outer loop
      vertex 29.33333 30.66667 12.36495
      vertex 32.00000 33.22222 13.22368
      vertex 29.33333 33.22222 12.03104
    endloop
  endfacet
  facet normal 0.469301 -0.386671 0.793878
    outer loop
      vertex 32.00000 30.66667 12.45971
      vertex 34.66667 30.66667 10.88331
      vertex 34.66667 33.22222 12.12803
    endloop
  endfacet
  facet normal 0.366295 -0.266514 0.891515
    outer loop
      vertex 32.00000 30.66667 12.45971
      vertex 34.66667 33.22222 12.12803
      vertex 32.00000 33.22222 13.22368
    endloop
  endfacet
  facet normal 0.473559 -0.292621 0.830732
    outer loop
      vertex 34.66667 30.66667 10.88331
      vertex 37.33333 30.66667 9.36318
      vertex 37.33333 33.22222 10.26336
    endloop
  endfacet
  facet normal 0.532219 -0.370718 0.761125
    outer loop
      vertex 34.66667 30.66667 10.88331
      vertex 37.33333 33.22222 10.26336
      vertex 34.66667 33.22222 12.12803
    endloop
  endfacet
  facet normal 0.442068 -0.131618 0.887273
    outer loop
      vertex 37.33333 30.66667 9.36318
      vertex 40.00000 30.66667 8.03456
      vertex 40.00000 33.22222 8.41365
    endloop
  endfacet
  facet normal 0.547480 -0.278022 0.789285
    outer loop
      vertex 37.33333 30.66667 9.36318
      vertex 40.00000 33.22222 8.41365
      vertex 37.33333 33.22222 10.26336
    endloop
  endfacet
  facet normal 0.037069 -0.076574 0.996375
    outer loop
      vertex 40.00000 30.66667 8.03456
      vertex 42.66667 30.66667 7.93535
      vertex 42.66667 33.22222 8.13175
    endloop
  endfacet
  facet normal 0.104001 -0.145939 0.983812
    outer loop
      vertex 40.00000 30.66667 8.03456
      vertex 42.66667 33.22222 8.13175
      vertex 40.00000 33.22222 8.41365
    endloop
  endfacet
  facet normal -0.198084 0.197213 0.960141
    outer loop
      vertex 42.66667 30.66667 7.93535
      vertex 45.33333 30.66667 8.48550
      vertex 45.33333 33.22222 7.96059
    endloop
  endfacet
  facet normal 0.063866 -0.076470 0.995024
    outer loop
      vertex 42.66667 30.66667 7.93535
      vertex 45.33333 33.22222 7.96059
      vertex 42.66667 33.22222 8.13175
    endloop
  endfacet
  facet normal -0.322056 0.183783 0.928711
    outer loop
      vertex 45.33333 30.66667 8.48550
      vertex 48.00000 30.66667 9.41024
      vertex 48.00000 33.22222 8.90452
    endloop
  endfacet
  facet normal -0.327601 0.190097 0.925495
    outer loop
      vertex 45.33333 30.66667 8.48550
      vertex 48.00000 33.22222 8.90452
      vertex 45.33333 33.22222 7.96059
    endloop
  endfacet
  facet normal 0.211252 0.111294 0.971075
    outer loop
      vertex 48.00000 30.66667 9.41024
      vertex 50.66667 30.66667 8.83012
      vertex 50.66667 33.22222 8.53723
    endloop
  endfacet
  facet normal 0.133897 0.192378 0.972143
    outer loop
      vertex 48.00000 30.66667 9.41024
      vertex 50.66667 33.22222 8.53723
      vertex 48.00000 33.22222 8.90452
    endloop
  endfacet
  facet normal -0.284978 0.007816 0.958502
    outer loop
      vertex 50.66667 30.66667 8.83012
      vertex 53.33333 30.66667 9.62296
      vertex 53.33333 33.22222 9.60212
    endloop
  endfacet
  facet normal -0.368775 0.105839 0.923473
    outer loop
      vertex 50.66667 30.66667 8.83012
      vertex 53.33333 33.22222 9.60212
      vertex 50.66667 33.22222 8.53723
    endloop
  endfacet
  facet normal -0.401773 0.081490 0.912106
    outer loop
      vertex 53.33333 30.66667 9.62296
      vertex 56.00000 30.66667 10.79760
      vertex 56.00000 33.22222 10.56928
    endloop
  endfacet
  facet normal -0.340943 0.007666 0.940053
    outer loop
      vertex 53.33333 30.66667 9.62296
      vertex 56.00000 33.22222 10.56928
      vertex 53.33333 33.22222 9.60212
    endloop
  endfacet
  facet normal 0.007021 0.106862 0.994249
    outer loop
      vertex 56.00000 30.66667 10.79760
      vertex 58.66667 30.66667 10.77877
      vertex 58.66667 33.22222 10.50410
    endloop
  endfacet
  facet normal 0.024338 0.088962 0.995738
    outer loop
      vertex 56.00000 30.66667 10.79760
      vertex 58.66667 33.22222 10.50410
      vertex 56.00000 33.22222 10.56928
    endloop
  endfacet
  facet normal -0.235482 0.250630 0.939006
    outer loop
      vertex 58.66667 30.66667 10.77877
      vertex 61.33333 30.66667 11.44751
      vertex 61.33333 33.22222 10.76541
    endloop
  endfacet
  facet normal -0.096971 0.106361 0.989588
    outer loop
      vertex 58.66667 30.66667 10.77877
      vertex 61.33333 33.22222 10.76541
      vertex 58.66667 33.22222 10.50410
    endloop
  endfacet
  facet normal -0.230598 0.072221 0.970365
    outer loop
      vertex 61.33333 30.66667 11.44751
      vertex 64.00000 30.66667 12.08122
      vertex 64.00000 33.22222 11.89102
    endloop
  endfacet
  facet normal -0.377629 0.238787 0.894638
    outer loop
      vertex 61.33333 30.66667 11.44751
      vertex 64.00000 33.22222 11.89102
      vertex 61.33333 33.22222 10.76541
    endloop
  endfacet
  facet normal -0.107677 -0.140332 0.984232
    outer loop
      vertex 64.00000 30.66667 12.08122
      vertex 66.66667 30.66667 12.37296
      vertex 66.66667 33.22222 12.73733
    endloop
  endfacet
  facet normal -0.301739 0.070762 0.950761
    outer loop
      vertex 64.00000 30.66667 12.08122
      vertex 66.66667 33.22222 12.73733
      vertex 64.00000 33.22222 11.89102
    endloop
  endfacet
  facet normal 0.543196 -0.254498 0.800106
    outer loop
      vertex 66.66667 30.66667 12.37296
      vertex 69.33333 30.66667 10.56255
      vertex 69.33333 33.22222 11.37542
    endloop
  endfacet
  facet normal 0.451210 -0.125967 0.883483
    outer loop
      vertex 66.66667 30.66667 12.37296
      vertex 69.33333 33.22222 11.37542
      vertex 66.66667 33.22222 12.73733
    endloop
  endfacet
  facet normal 0.471959 -0.413520 0.778624
    outer loop
      vertex 69.33333 30.66667 10.56255
      vertex 72.00000 30.66667 8.94616
      vertex 72.00000 33.22222 10.30339
    endloop
  endfacet
  facet normal 0.357744 -0.283055 0.889887
    outer loop
      vertex 69.33333 30.66667 10.56255
      vertex 72.00000 33.22222 10.30339
      vertex 69.33333 33.22222 11.37542
    endloop
  endfacet
  facet normal 0.542129 -0.404095 0.736753
    outer loop
      vertex 72.00000 30.66667 8.94616
      vertex 74.66667 30.66667 6.98393
      vertex 74.66667 33.22222 8.38560
    endloop
  endfacet
  facet normal 0.536148 -0.395933 0.745508
    outer loop
      vertex 72.00000 30.66667 8.94616
      vertex 74.66667 33.22222 8.38560
      vertex 72.00000 33.22222 10.30339
    endloop
  endfacet
  facet normal -0.246258 -0.098260 0.964211
    outer loop
      vertex 74.66667 30.66667 6.98393
      vertex 77.33333 30.66667 7.66499
      vertex 77.33333 33.22222 7.92542
    endloop
  endfacet
  facet normal 0.149601 -0.475484 0.866911
    outer loop
      vertex 74.66667 30.66667 6.98393
      vertex 77.33333 33.22222 7.92542
      vertex 74.66667 33.22222 8.38560
    endloop
  endfacet
  facet normal -0.103579 0.305378 0.946581
    outer loop
      vertex 77.33333 30.66667 7.66499
      vertex 80.00000 30.66667 7.95679
      vertex 80.00000 33.22222 7.13234
    endloop
  endfacet
  facet normal 0.283715 -0.097217 0.953968
    outer loop
      vertex 77.33333 30.66667 7.66499
      vertex 80.00000 33.22222 7.13234
      vertex 77.33333 33.22222 7.92542
    endloop
  endfacet
  facet normal -0.332569 0.376793 0.864537
    outer loop
      vertex 80.00000 30.66667 7.95679
      vertex 82.66667 30.66667 8.98260
      vertex 82.66667 33.22222 7.86881
    endloop
  endfacet
  facet normal -0.254203 0.296944 0.920438
    outer loop
      vertex 80.00000 30.66667 7.95679
      vertex 82.66667 33.22222 7.86881
      vertex 80.00000 33.22222 7.13234
    endloop
  endfacet
  facet normal -0.485544 0.346317 0.802690
    outer loop
      vertex 82.66667 30.66667 8.98260
      vertex 85.33333 30.66667 10.59565
      vertex 85.33333 33.22222 9.49307
    endloop
  endfacet
  facet normal -0.487521 0.348838 0.800397
    outer loop
      vertex 82.66667 30.66667 8.98260
      vertex 85.33333 33.22222 9.49307
      vertex 82.66667 33.22222 7.86881
    endloop
  endfacet
  facet normal -0.572567 0.131577 0.809231
    outer loop
      vertex 85.33333 30.66667 10.59565
      vertex 88.00000 30.66667 12.48244
      vertex 88.00000 33.22222 12.06692
    endloop
  endfacet
  facet normal -0.663250 0.296476 0.687169
    outer loop
      vertex 85.33333 30.66667 10.59565
      vertex 88.00000 33.22222 12.06692
      vertex 85.33333 33.22222 9.49307
    endloop
  endfacet
  facet normal 0.160588 -0.023707 0.986737
    outer loop
      vertex 88.00000 30.66667 12.48244
      vertex 90.66667 30.66667 12.04845
      vertex 90.66667 33.22222 12.10985
    endloop
  endfacet
  facet normal -0.015888 0.160467 0.986913
    outer loop
      vertex 88.00000 30.66667 12.48244
      vertex 90.66667 33.22222 12.10985
      vertex 88.00000 33.22222 12.06692
    endloop
  endfacet
  facet normal 0.297198 -0.142042 0.944191
    outer loop
      vertex 90.66667 30.66667 12.04845
      vertex 93.33333 30.66667 11.20908
      vertex 93.33333 33.22222 11.59353
    endloop
  endfacet
  facet normal 0.190037 -0.023582 0.981494
    outer loop
      vertex 90.66667 30.66667 12.04845
      vertex 93.33333 33.22222 11.59353
      vertex 90.66667 33.22222 12.10985
    endloop
  endfacet
  facet normal 0.154673 -0.186025 0.970294
    outer loop
      vertex 93.33333 30.66667 11.20908
      vertex 96.00000 30.66667 10.78399
      vertex 96.00000 33.22222 11.27394
    endloop
  endfacet
  facet normal 0.117689 -0.147730 0.982001
    outer loop
      vertex 93.33333 30.66667 11.20908
      vertex 96.00000 33.22222 11.27394
      vertex 93.33333 33.22222 11.59353
    endloop
  endfacet
  facet normal 0.033327 -0.226190 0.973513
    outer loop
      vertex 0.00000 33.22222 11.27394
      vertex 2.66667 33.22222 11.18265
      vertex 2.66667 35.77778 11.77642
    endloop
  endfacet
  facet normal 0.017984 -0.210932 0.977335
    outer loop
      vertex 0.00000 33.22222 11.27394
      vertex 2.66667 35.77778 11.77642
      vertex 0.00000 35.77778 11.82549
    endloop
  endfacet
  facet normal 0.341412 0.000118 0.939914
    outer loop
      vertex 2.66667 33.22222 11.18265
      vertex 5.33333 33.22222 10.21402
      vertex 5.33333 35.77778 10.21370
    endloop
  endfacet
  facet normal 0.495738 -0.196549 0.845939
    outer loop
      vertex 2.66667 33.22222 11.18265
      vertex 5.33333 35.77778 10.21370
      vertex 2.66667 35.77778 11.77642
    endloop
  endfacet
  facet normal 0.173064 0.015164 0.984794
    outer loop
      vertex 5.33333 33.22222 10.21402
      vertex 8.00000 33.22222 9.74539
      vertex 8.00000 35.77778 9.70604
    endloop
  endfacet
  facet normal 0.187014 0.000123 0.982357
    outer loop
      vertex 5.33333 33.22222 10.21402
      vertex 8.00000 35.77778 9.70604
      vertex 5.33333 35.77778 10.21370
    endloop
  endfacet
  facet normal 0.109459 -0.127229 0.985815
    outer loop
      vertex 8.00000 33.22222 9.74539
      vertex 10.66667 33.22222 9.44930
      vertex 10.66667 35.77778 9.77912
    endloop
  endfacet
  facet normal -0.027391 0.015390 0.999506
    outer loop
      vertex 8.00000 33.22222 9.74539
      vertex 10.66667 35.77778 9.77912
      vertex 8.00000 35.77778 9.70604
    endloop
  endfacet
  facet normal 0.167479 -0.195639 0.966269
    outer loop
      vertex 10.66667 33.22222 9.44930
      vertex 13.33333 33.22222 8.98710
      vertex 13.33333 35.77778 9.50452
    endloop
  endfacet
  facet normal 0.101600 -0.127336 0.986642
    outer loop
      vertex 10.66667 33.22222 9.44930
      vertex 13.33333 35.77778 9.50452
      vertex 10.66667 35.77778 9.77912
    endloop
  endfacet
  facet normal 0.262261 -0.114636 0.958164
    outer loop
      vertex 13.33333 33.22222 8.98710
      vertex 16.00000 33.22222 8.25720
      vertex 16.00000 35.77778 8.56295
    endloop
  endfacet
  facet normal 0.327037 -0.187530 0.926218
    outer loop
      vertex 13.33333 33.22222 8.98710
      vertex 16.00000 35.77778 8.56295
      vertex 13.33333 35.77778 9.50452
    endloop
  endfacet
  facet normal 0.289939 -0.138752 0.946934
    outer loop
      vertex 16.00000 33.22222 8.25720
      vertex 18.66667 33.22222 7.44070
      vertex 18.66667 35.77778 7.81516
    endloop
  endfacet
  facet normal 0.268232 -0.114441 0.956533
    outer loop
      vertex 16.00000 33.22222 8.25720
      vertex 18.66667 35.77778 7.81516
      vertex 16.00000 35.77778 8.56295
    endloop
  endfacet
  facet normal -0.319602 0.165704 0.932951
    outer loop
      vertex 18.66667 33.22222 7.44070
      vertex 21.33333 33.22222 8.35422
      vertex 21.33333 35.77778 7.90032
    endloop
  endfacet
  facet normal -0.031582 -0.144907 0.988941
    outer loop
      vertex 18.66667 33.22222 7.44070
      vertex 21.33333 35.77778 7.90032
      vertex 18.66667 35.77778 7.81516
    endloop
  endfacet
  facet normal -0.534524 0.331179 0.777564
    outer loop
      vertex 21.33333 33.22222 8.35422
      vertex 24.00000 33.22222 10.18738
      vertex 24.00000 35.77778 9.09892
    endloop
  endfacet
  facet normal -0.404690 0.159916 0.900363
    outer loop
      vertex 21.33333 33.22222 8.35422
      vertex 24.00000 35.77778 9.09892
      vertex 21.33333 35.77778 7.90032
    endloop
  endfacet
  facet normal -0.491088 0.398806 0.774459
    outer loop
      vertex 24.00000 33.22222 10.18738
      vertex 26.66667 33.22222 11.87833
      vertex 26.66667 35.77778 10.56235
    endloop
  endfacet
  facet normal -0.450707 0.349799 0.821282
    outer loop
      vertex 24.00000 33.22222 10.18738
      vertex 26.66667 35.77778 10.56235
      vertex 24.00000 35.77778 9.09892
    endloop
  endfacet
  facet normal -0.054701 0.290829 0.955210
    outer loop
      vertex 26.66667 33.22222 11.87833
      vertex 29.33333 33.22222 12.03104
      vertex 29.33333 35.77778 11.25296
    endloop
  endfacet
  facet normal -0.224375 0.446141 0.866380
    outer loop
      vertex 26.66667 33.22222 11.87833
      vertex 29.33333 35.77778 11.25296
      vertex 26.66667 35.77778 10.56235
    endloop
  endfacet
  facet normal -0.408261 0.005926 0.912846
    outer loop
      vertex 29.33333 33.22222 12.03104
      vertex 32.00000 33.22222 13.22368
      vertex 32.00000 35.77778 13.20709
    endloop
  endfacet
  facet normal -0.574026 0.238498 0.783334
    outer loop
      vertex 29.33333 33.22222 12.03104
      vertex 32.00000 35.77778 13.20709
      vertex 29.33333 35.77778 11.25296
    endloop
  endfacet
  facet normal 0.362582 -0.299614 0.882477
    outer loop
      vertex 32.00000 33.22222 13.22368
      vertex 34.66667 33.22222 12.12803
      vertex 34.66667 35.77778 12.99568
    endloop
  endfacet
  facet normal 0.079029 0.006471 0.996851
    outer loop
      vertex 32.00000 33.22222 13.22368
      vertex 34.66667 35.77778 12.99568
      vertex 32.00000 35.77778 13.20709
    endloop
  endfacet
  facet normal 0.537817 -0.345239 0.769131
    outer loop
      vertex 34.66667 33.22222 12.12803
      vertex 37.33333 33.22222 10.26336
      vertex 37.33333 35.77778 11.41047
    endloop
  endfacet
  facet normal 0.490524 -0.280156 0.825166
    outer loop
      vertex 34.66667 33.22222 12.12803
      vertex 37.33333 35.77778 11.41047
      vertex 34.66667 35.77778 12.99568
    endloop
  endfacet
  facet normal 0.546268 -0.285266 0.787537
    outer loop
      vertex 37.33333 33.22222 10.26336
      vertex 40.00000 33.22222 8.41365
      vertex 40.00000 35.77778 9.33934
    endloop
  endfacet
  facet normal 0.578143 -0.334130 0.744384
    outer loop
      vertex 37.33333 33.22222 10.26336
      vertex 40.00000 35.77778 9.33934
      vertex 37.33333 35.77778 11.41047
    endloop
  endfacet
  facet normal 0.100931 -0.279706 0.954766
    outer loop
      vertex 40.00000 33.22222 8.41365
      vertex 42.66667 33.22222 8.13175
      vertex 42.66667 35.77778 8.88042
    endloop
  endfacet
  facet normal 0.159729 -0.336199 0.928147
    outer loop
      vertex 40.00000 33.22222 8.41365
      vertex 42.66667 35.77778 8.88042
      vertex 40.00000 35.77778 9.33934
    endloop
  endfacet
  facet normal 0.063866 0.076470 0.995024
    outer loop
      vertex 42.66667 33.22222 8.13175
      vertex 45.33333 33.22222 7.96059
      vertex 45.33333 35.77778 7.76419
    endloop
  endfacet
  facet normal 0.372754 -0.260880 0.890504
    outer loop
      vertex 42.66667 33.22222 8.13175
      vertex 45.33333 35.77778 7.76419
      vertex 42.66667 35.77778 8.88042
    endloop
  endfacet
  facet normal -0.322996 0.251084 0.912486
    outer loop
      vertex 45.33333 33.22222 7.96059
      vertex 48.00000 33.22222 8.90452
      vertex 48.00000 35.77778 8.20132
    endloop
  endfacet
  facet normal -0.161301 0.075623 0.984004
    outer loop
      vertex 45.33333 33.22222 7.96059
      vertex 48.00000 35.77778 8.20132
      vertex 45.33333 35.77778 7.76419
    endloop
  endfacet
  facet normal 0.134941 0.148107 0.979722
    outer loop
      vertex 48.00000 33.22222 8.90452
      vertex 50.66667 33.22222 8.53723
      vertex 50.66667 35.77778 8.15090
    endloop
  endfacet
  facet normal 0.018227 0.265260 0.964005
    outer loop
      vertex 48.00000 33.22222 8.90452
      vertex 50.66667 35.77778 8.15090
      vertex 48.00000 35.77778 8.20132
    endloop
  endfacet
  facet normal -0.370602 0.037139 0.928049
    outer loop
      vertex 50.66667 33.22222 8.53723
      vertex 53.33333 33.22222 9.60212
      vertex 53.33333 35.77778 9.49985
    endloop
  endfacet
  facet normal -0.447338 0.133684 0.884317
    outer loop
      vertex 50.66667 33.22222 8.53723
      vertex 53.33333 35.77778 9.49985
      vertex 50.66667 35.77778 8.15090
    endloop
  endfacet
  facet normal -0.339777 0.082981 0.936838
    outer loop
      vertex 53.33333 33.22222 9.60212
      vertex 56.00000 33.22222 10.56928
      vertex 56.00000 35.77778 10.34292
    endloop
  endfacet
  facet normal -0.301225 0.038129 0.952790
    outer loop
      vertex 53.33333 33.22222 9.60212
      vertex 56.00000 35.77778 10.34292
      vertex 53.33333 35.77778 9.49985
    endloop
  endfacet
  facet normal 0.024433 -0.014097 0.999602
    outer loop
      vertex 56.00000 33.22222 10.56928
      vertex 58.66667 33.22222 10.50410
      vertex 58.66667 35.77778 10.54014
    endloop
  endfacet
  facet normal -0.073470 0.087992 0.993408
    outer loop
      vertex 56.00000 33.22222 10.56928
      vertex 58.66667 35.77778 10.54014
      vertex 56.00000 35.77778 10.34292
    endloop
  endfacet
  facet normal -0.096133 0.168328 0.981032
    outer loop
      vertex 58.66667 33.22222 10.50410
      vertex 61.33333 33.22222 10.76541
      vertex 61.33333 35.77778 10.32692
    endloop
  endfacet
  facet normal 0.079695 -0.014056 0.996720
    outer loop
      vertex 58.66667 33.22222 10.50410
      vertex 61.33333 35.77778 10.32692
      vertex 58.66667 35.77778 10.54014
    endloop
  endfacet
  facet normal -0.385362 0.134184 0.912957
    outer loop
      vertex 61.33333 33.22222 10.76541
      vertex 64.00000 33.22222 11.89102
      vertex 64.00000 35.77778 11.51541
    endloop
  endfacet
  facet normal -0.402174 0.154832 0.902376
    outer loop
      vertex 61.33333 33.22222 10.76541
      vertex 64.00000 35.77778 11.51541
      vertex 61.33333 35.77778 10.32692
    endloop
  endfacet
  facet normal -0.301594 0.077227 0.950304
    outer loop
      vertex 64.00000 33.22222 11.89102
      vertex 66.66667 33.22222 12.73733
      vertex 66.66667 35.77778 12.52965
    endloop
  endfacet
  facet normal -0.352187 0.136098 0.925981
    outer loop
      vertex 64.00000 33.22222 11.89102
      vertex 66.66667 35.77778 12.52965
      vertex 64.00000 35.77778 11.51541
    endloop
  endfacet
  facet normal 0.451671 -0.117720 0.884384
    outer loop
      vertex 66.66667 33.22222 12.73733
      vertex 69.33333 33.22222 11.37542
      vertex 69.33333 35.77778 11.71559
    endloop
  endfacet
  facet normal 0.291094 0.077491 0.953551
    outer loop
      vertex 66.66667 33.22222 12.73733
      vertex 69.33333 35.77778 11.71559
      vertex 66.66667 35.77778 12.52965
    endloop
  endfacet
  facet normal 0.351445 -0.335010 0.874217
    outer loop
      vertex 69.33333 33.22222 11.37542
      vertex 72.00000 33.22222 10.30339
      vertex 72.00000 35.77778 11.28271
    endloop
  endfacet
  facet normal 0.158867 -0.130270 0.978668
    outer loop
      vertex 69.33333 33.22222 11.37542
      vertex 72.00000 35.77778 11.28271
      vertex 69.33333 35.77778 11.71559
    endloop
  endfacet
  facet normal 0.519441 -0.456612 0.722279
    outer loop
      vertex 72.00000 33.22222 10.30339
      vertex 74.66667 33.22222 8.38560
      vertex 74.66667 35.77778 10.00118
    endloop
  endfacet
  facet normal 0.409417 -0.326471 0.851935
    outer loop
      vertex 72.00000 33.22222 10.30339
      vertex 74.66667 35.77778 10.00118
      vertex 72.00000 35.77778 11.28271
    endloop
  endfacet
  facet normal 0.162936 -0.286300 0.944184
    outer loop
      vertex 74.66667 33.22222 8.38560
      vertex 77.33333 33.22222 7.92542
      vertex 77.33333 35.77778 8.70033
    endloop
  endfacet
  facet normal 0.381200 -0.494010 0.781435
    outer loop
      vertex 74.66667 33.22222 8.38560
      vertex 77.33333 35.77778 8.70033
      vertex 74.66667 35.77778 10.00118
    endloop
  endfacet
  facet normal 0.284340 0.071272 0.956071
    outer loop
      vertex 77.33333 33.22222 7.92542
      vertex 80.00000 33.22222 7.13234
      vertex 80.00000 35.77778 6.94183
    endloop
  endfacet
  facet normal 0.533681 -0.245400 0.809298
    outer loop
      vertex 77.33333 33.22222 7.92542
      vertex 80.00000 35.77778 6.94183
      vertex 77.33333 35.77778 8.70033
    endloop
  endfacet
  facet normal -0.257026 0.260407 0.930659
    outer loop
      vertex 80.00000 33.22222 7.13234
      vertex 82.66667 33.22222 7.86881
      vertex 82.66667 35.77778 7.15374
    endloop
  endfacet
  facet normal -0.078999 0.074109 0.994116
    outer loop
      vertex 80.00000 33.22222 7.13234
      vertex 82.66667 35.77778 7.15374
      vertex 80.00000 35.77778 6.94183
    endloop
  endfacet
  facet normal -0.479617 0.387218 0.787420
    outer loop
      vertex 82.66667 33.22222 7.86881
      vertex 85.33333 33.22222 9.49307
      vertex 85.33333 35.77778 8.23636
    endloop
  endfacet
  facet normal -0.364127 0.250961 0.896900
    outer loop
      vertex 82.66667 33.22222 7.86881
      vertex 85.33333 35.77778 8.23636
      vertex 82.66667 35.77778 7.15374
    endloop
  endfacet
  facet normal -0.662032 0.302068 0.685907
    outer loop
      vertex 85.33333 33.22222 9.49307
      vertex 88.00000 33.22222 12.06692
      vertex 88.00000 35.77778 10.94147
    endloop
  endfacet
  facet normal -0.673163 0.326328 0.663597
    outer loop
      vertex 85.33333 33.22222 9.49307
      vertex 88.00000 35.77778 10.94147
      vertex 85.33333 35.77778 8.23636
    endloop
  endfacet
  facet normal -0.015650 0.233915 0.972131
    outer loop
      vertex 88.00000 33.22222 12.06692
      vertex 90.66667 33.22222 12.10985
      vertex 90.66667 35.77778 11.49493
    endloop
  endfacet
  facet normal -0.186607 0.395960 0.899107
    outer loop
      vertex 88.00000 33.22222 12.06692
      vertex 90.66667 35.77778 11.49493
      vertex 88.00000 35.77778 10.94147
    endloop
  endfacet
  facet normal 0.189456 -0.081605 0.978492
    outer loop
      vertex 90.66667 33.22222 12.10985
      vertex 93.33333 33.22222 11.59353
      vertex 93.33333 35.77778 11.80666
    endloop
  endfacet
  facet normal -0.112928 0.232447 0.966031
    outer loop
      vertex 90.66667 33.22222 12.10985
      vertex 93.33333 35.77778 11.80666
      vertex 90.66667 35.77778 11.49493
    endloop
  endfacet
  facet normal 0.116353 -0.209533 0.970854
    outer loop
      vertex 93.33333 33.22222 11.59353
      vertex 96.00000 33.22222 11.27394
      vertex 96.00000 35.77778 11.82549
    endloop
  endfacet
  facet normal -0.007037 -0.083108 0.996516
    outer loop
      vertex 93.33333 33.22222 11.59353
      vertex 96.00000 35.77778 11.82549
      vertex 93.33333 35.77778 11.80666
    endloop
  endfacet
  facet normal 0.017836 -0.245321 0.969278
    outer loop
      vertex 0.00000 35.77778 11.82549
      vertex 2.66667 35.77778 11.77642
      vertex 2.66667 38.33333 12.42322
    endloop
  endfacet
  facet normal -0.103291 -0.123073 0.987008
    outer loop
      vertex 0.00000 35.77778 11.82549
      vertex 2.66667 38.33333 12.42322
      vertex 0.00000 38.33333 12.14415
    endloop
  endfacet
  facet normal 0.501412 -0.128453 0.855620
    outer loop
      vertex 2.66667 35.77778 11.77642
      vertex 5.33333 35.77778 10.21370
      vertex 5.33333 38.33333 10.59736
    endloop
  endfacet
  facet normal 0.553028 -0.204424 0.807695
    outer loop
      vertex 2.66667 35.77778 11.77642
      vertex 5.33333 38.33333 10.59736
      vertex 2.66667 38.33333 12.42322
    endloop
  endfacet
  facet normal 0.186761 -0.051928 0.981032
    outer loop
      vertex 5.33333 35.77778 10.21370
      vertex 8.00000 35.77778 9.70604
      vertex 8.00000 38.33333 9.84131
    endloop
  endfacet
  facet normal 0.269966 -0.142952 0.952199
    outer loop
      vertex 5.33333 35.77778 10.21370
      vertex 8.00000 38.33333 9.84131
      vertex 5.33333 38.33333 10.59736
    endloop
  endfacet
  facet normal -0.027336 -0.065659 0.997468
    outer loop
      vertex 8.00000 35.77778 9.70604
      vertex 10.66667 35.77778 9.77912
      vertex 10.66667 38.33333 9.94734
    endloop
  endfacet
  facet normal -0.039674 -0.052816 0.997816
    outer loop
      vertex 8.00000 35.77778 9.70604
      vertex 10.66667 38.33333 9.94734
      vertex 8.00000 38.33333 9.84131
    endloop
  endfacet
  facet normal 0.101473 -0.136598 0.985416
    outer loop
      vertex 10.66667 35.77778 9.77912
      vertex 13.33333 35.77778 9.50452
      vertex 13.33333 38.33333 9.85877
    endloop
  endfacet
  facet normal 0.033124 -0.065647 0.997293
    outer loop
      vertex 10.66667 35.77778 9.77912
      vertex 13.33333 38.33333 9.85877
      vertex 10.66667 38.33333 9.94734
    endloop
  endfacet
  facet normal 0.332269 -0.063609 0.941037
    outer loop
      vertex 13.33333 35.77778 9.50452
      vertex 16.00000 35.77778 8.56295
      vertex 16.00000 38.33333 8.73569
    endloop
  endfacet
  facet normal 0.385008 -0.126722 0.914172
    outer loop
      vertex 13.33333 35.77778 9.50452
      vertex 16.00000 38.33333 8.73569
      vertex 13.33333 38.33333 9.85877
    endloop
  endfacet
  facet normal 0.263126 -0.224305 0.938324
    outer loop
      vertex 16.00000 35.77778 8.56295
      vertex 18.66667 35.77778 7.81516
      vertex 18.66667 38.33333 8.42606
    endloop
  endfacet
  facet normal 0.115077 -0.066992 0.991095
    outer loop
      vertex 16.00000 35.77778 8.56295
      vertex 18.66667 38.33333 8.42606
      vertex 16.00000 38.33333 8.73569
    endloop
  endfacet
  facet normal -0.031863 -0.058876 0.997757
    outer loop
      vertex 18.66667 35.77778 7.81516
      vertex 21.33333 35.77778 7.90032
      vertex 21.33333 38.33333 8.05112
    endloop
  endfacet
  facet normal 0.135489 -0.230354 0.963628
    outer loop
      vertex 18.66667 35.77778 7.81516
      vertex 21.33333 38.33333 8.05112
      vertex 18.66667 38.33333 8.42606
    endloop
  endfacet
  facet normal -0.399739 0.221966 0.889348
    outer loop
      vertex 21.33333 35.77778 7.90032
      vertex 24.00000 35.77778 9.09892
      vertex 24.00000 38.33333 8.46110
    endloop
  endfacet
  facet normal -0.151699 -0.058225 0.986710
    outer loop
      vertex 21.33333 35.77778 7.90032
      vertex 24.00000 38.33333 8.46110
      vertex 21.33333 38.33333 8.05112
    endloop
  endfacet
  facet normal -0.448990 0.359215 0.818152
    outer loop
      vertex 24.00000 35.77778 9.09892
      vertex 26.66667 35.77778 10.56235
      vertex 26.66667 38.33333 9.44032
    endloop
  endfacet
  facet normal -0.335614 0.228109 0.913964
    outer loop
      vertex 24.00000 35.77778 9.09892
      vertex 26.66667 38.33333 9.44032
      vertex 24.00000 38.33333 8.46110
    endloop
  endfacet
  facet normal -0.236257 0.334605 0.912262
    outer loop
      vertex 26.66667 35.77778 10.56235
      vertex 29.33333 35.77778 11.25296
      vertex 29.33333 38.33333 10.31562
    endloop
  endfacet
  facet normal -0.287828 0.385002 0.876886
    outer loop
      vertex 26.66667 35.77778 10.56235
      vertex 29.33333 38.33333 10.31562
      vertex 26.66667 38.33333 9.44032
    endloop
  endfacet
  facet normal -0.575632 0.227151 0.785526
    outer loop
      vertex 29.33333 35.77778 11.25296
      vertex 32.00000 35.77778 13.20709
      vertex 32.00000 38.33333 12.46810
    endloop
  endfacet
  facet normal -0.603977 0.274450 0.748257
    outer loop
      vertex 29.33333 35.77778 11.25296
      vertex 32.00000 38.33333 12.46810
      vertex 29.33333 38.33333 10.31562
    endloop
  endfacet
  facet normal 0.078862 -0.065254 0.994748
    outer loop
      vertex 32.00000 35.77778 13.20709
      vertex 34.66667 35.77778 12.99568
      vertex 34.66667 38.33333 13.16332
    endloop
  endfacet
  facet normal -0.242943 0.269467 0.931862
    outer loop
      vertex 32.00000 35.77778 13.20709
      vertex 34.66667 38.33333 13.16332
      vertex 32.00000 38.33333 12.46810
    endloop
  endfacet
  facet normal 0.484960 -0.315076 0.815807
    outer loop
      vertex 34.66667 35.77778 12.99568
      vertex 37.33333 35.77778 11.41047
      vertex 37.33333 38.33333 12.39746
    endloop
  endfacet
  facet normal 0.275492 -0.062925 0.959242
    outer loop
      vertex 34.66667 35.77778 12.99568
      vertex 37.33333 38.33333 12.39746
      vertex 34.66667 38.33333 13.16332
    endloop
  endfacet
  facet normal 0.574164 -0.351891 0.739262
    outer loop
      vertex 37.33333 35.77778 11.41047
      vertex 40.00000 35.77778 9.33934
      vertex 40.00000 38.33333 10.55579
    endloop
  endfacet
  facet normal 0.541584 -0.302867 0.784193
    outer loop
      vertex 37.33333 35.77778 11.41047
      vertex 40.00000 38.33333 10.55579
      vertex 37.33333 38.33333 12.39746
    endloop
  endfacet
  facet normal 0.153787 -0.421661 0.893617
    outer loop
      vertex 40.00000 35.77778 9.33934
      vertex 42.66667 35.77778 8.88042
      vertex 42.66667 38.33333 10.08628
    endloop
  endfacet
  facet normal 0.157003 -0.424465 0.891728
    outer loop
      vertex 40.00000 35.77778 9.33934
      vertex 42.66667 38.33333 10.08628
      vertex 40.00000 38.33333 10.55579
    endloop
  endfacet
  facet normal 0.383278 -0.121194 0.915647
    outer loop
      vertex 42.66667 35.77778 8.88042
      vertex 45.33333 35.77778 7.76419
      vertex 45.33333 38.33333 8.10244
    endloop
  endfacet
  facet normal 0.558220 -0.354062 0.750354
    outer loop
      vertex 42.66667 35.77778 8.88042
      vertex 45.33333 38.33333 8.10244
      vertex 42.66667 38.33333 10.08628
    endloop
  endfacet
  facet normal -0.158091 0.211907 0.964418
    outer loop
      vertex 45.33333 35.77778 7.76419
      vertex 48.00000 35.77778 8.20132
      vertex 48.00000 38.33333 7.63980
    endloop
  endfacet
  facet normal 0.169501 -0.129316 0.977009
    outer loop
      vertex 45.33333 35.77778 7.76419
      vertex 48.00000 38.33333 7.63980
      vertex 45.33333 38.33333 8.10244
    endloop
  endfacet
  facet normal 0.018655 0.161893 0.986632
    outer loop
      vertex 48.00000 35.77778 8.20132
      vertex 50.66667 35.77778 8.15090
      vertex 50.66667 38.33333 7.73157
    endloop
  endfacet
  facet normal -0.033593 0.214485 0.976149
    outer loop
      vertex 48.00000 35.77778 8.20132
      vertex 50.66667 38.33333 7.73157
      vertex 48.00000 38.33333 7.63980
    endloop
  endfacet
  facet normal -0.448090 0.120693 0.885804
    outer loop
      vertex 50.66667 35.77778 8.15090
      vertex 53.33333 35.77778 9.49985
      vertex 53.33333 38.33333 9.15165
    endloop
  endfacet
  facet normal -0.465184 0.143335 0.873533
    outer loop
      vertex 50.66667 35.77778 8.15090
      vertex 53.33333 38.33333 9.15165
      vertex 50.66667 38.33333 7.73157
    endloop
  endfacet
  facet normal -0.296688 0.176943 0.938439
    outer loop
      vertex 53.33333 35.77778 9.49985
      vertex 56.00000 35.77778 10.34292
      vertex 56.00000 38.33333 9.86107
    endloop
  endfacet
  facet normal -0.254890 0.130546 0.958117
    outer loop
      vertex 53.33333 35.77778 9.49985
      vertex 56.00000 38.33333 9.86107
      vertex 53.33333 38.33333 9.15165
    endloop
  endfacet
  facet normal -0.073753 0.008593 0.997240
    outer loop
      vertex 56.00000 35.77778 10.34292
      vertex 58.66667 35.77778 10.54014
      vertex 58.66667 38.33333 10.51812
    endloop
  endfacet
  facet normal -0.235327 0.180082 0.955087
    outer loop
      vertex 56.00000 35.77778 10.34292
      vertex 58.66667 38.33333 10.51812
      vertex 56.00000 38.33333 9.86107
    endloop
  endfacet
  facet normal 0.079563 0.059294 0.995065
    outer loop
      vertex 58.66667 35.77778 10.54014
      vertex 61.33333 35.77778 10.32692
      vertex 61.33333 38.33333 10.17464
    endloop
  endfacet
  facet normal 0.127745 0.008546 0.991770
    outer loop
      vertex 58.66667 35.77778 10.54014
      vertex 61.33333 38.33333 10.17464
      vertex 58.66667 38.33333 10.51812
    endloop
  endfacet
  facet normal -0.405164 0.096976 0.909086
    outer loop
      vertex 61.33333 35.77778 10.32692
      vertex 64.00000 35.77778 11.51541
      vertex 64.00000 38.33333 11.24280
    endloop
  endfacet
  facet normal -0.371271 0.055231 0.926881
    outer loop
      vertex 61.33333 35.77778 10.32692
      vertex 64.00000 38.33333 11.24280
      vertex 61.33333 38.33333 10.17464
    endloop
  endfacet
  facet normal -0.349107 0.188723 0.917882
    outer loop
      vertex 64.00000 35.77778 11.51541
      vertex 66.66667 35.77778 12.52965
      vertex 66.66667 38.33333 12.00421
    endloop
  endfacet
  facet normal -0.273123 0.102039 0.956552
    outer loop
      vertex 64.00000 35.77778 11.51541
      vertex 66.66667 38.33333 12.00421
      vertex 64.00000 38.33333 11.24280
    endloop
  endfacet
  facet normal 0.291791 0.035166 0.955835
    outer loop
      vertex 66.66667 35.77778 12.52965
      vertex 69.33333 35.77778 11.71559
      vertex 69.33333 38.33333 11.62157
    endloop
  endfacet
  facet normal 0.139182 0.199434 0.969976
    outer loop
      vertex 66.66667 35.77778 12.52965
      vertex 69.33333 38.33333 11.62157
      vertex 66.66667 38.33333 12.00421
    endloop
  endfacet
  facet normal 0.158943 -0.126586 0.979139
    outer loop
      vertex 69.33333 35.77778 11.71559
      vertex 72.00000 35.77778 11.28271
      vertex 72.00000 38.33333 11.61310
    endloop
  endfacet
  facet normal 0.003174 0.036765 0.999319
    outer loop
      vertex 69.33333 35.77778 11.71559
      vertex 72.00000 38.33333 11.61310
      vertex 69.33333 38.33333 11.62157
    endloop
  endfacet
  facet normal 0.394789 -0.411444 0.821496
    outer loop
      vertex 72.00000 35.77778 11.28271
      vertex 74.66667 35.77778 10.00118
      vertex 74.66667 38.33333 11.28112
    endloop
  endfacet
  facet normal 0.122534 -0.127250 0.984273
    outer loop
      vertex 72.00000 35.77778 11.28271
      vertex 74.66667 38.33333 11.28112
      vertex 72.00000 38.33333 11.61310
    endloop
  endfacet
  facet normal 0.413878 -0.329974 0.848423
    outer loop
      vertex 74.66667 35.77778 10.00118
      vertex 77.33333 35.77778 8.70033
      vertex 77.33333 38.33333 9.69425
    endloop
  endfacet
  facet normal 0.469722 -0.395341 0.789346
    outer loop
      vertex 74.66667 35.77778 10.00118
      vertex 77.33333 38.33333 9.69425
      vertex 74.66667 38.33333 11.28112
    endloop
  endfacet
  facet normal 0.543347 -0.160842 0.823956
    outer loop
      vertex 77.33333 35.77778 8.70033
      vertex 80.00000 35.77778 6.94183
      vertex 80.00000 38.33333 7.44069
    endloop
  endfacet
  facet normal 0.618743 -0.284759 0.732168
    outer loop
      vertex 77.33333 35.77778 8.70033
      vertex 80.00000 38.33333 7.44069
      vertex 77.33333 38.33333 9.69425
    endloop
  endfacet
  facet normal -0.079128 0.047232 0.995745
    outer loop
      vertex 80.00000 35.77778 6.94183
      vertex 82.66667 35.77778 7.15374
      vertex 82.66667 38.33333 7.03252
    endloop
  endfacet
  facet normal 0.148561 -0.189464 0.970584
    outer loop
      vertex 80.00000 35.77778 6.94183
      vertex 82.66667 38.33333 7.03252
      vertex 80.00000 38.33333 7.44069
    endloop
  endfacet
  facet normal -0.356433 0.319622 0.877950
    outer loop
      vertex 82.66667 35.77778 7.15374
      vertex 85.33333 35.77778 8.23636
      vertex 85.33333 38.33333 7.30600
    endloop
  endfacet
  facet normal -0.101907 0.047134 0.993677
    outer loop
      vertex 82.66667 35.77778 7.15374
      vertex 85.33333 38.33333 7.30600
      vertex 82.66667 38.33333 7.03252
    endloop
  endfacet
  facet normal -0.656892 0.386214 0.647558
    outer loop
      vertex 85.33333 35.77778 8.23636
      vertex 88.00000 35.77778 10.94147
      vertex 88.00000 38.33333 9.41730
    endloop
  endfacet
  facet normal -0.596899 0.274465 0.753911
    outer loop
      vertex 85.33333 35.77778 8.23636
      vertex 88.00000 38.33333 9.41730
      vertex 85.33333 38.33333 7.30600
    endloop
  endfacet
  facet normal -0.182849 0.436360 0.880997
    outer loop
      vertex 88.00000 35.77778 10.94147
      vertex 90.66667 35.77778 11.49493
      vertex 90.66667 38.33333 10.22916
    endloop
  endfacet
  facet normal -0.252969 0.495570 0.830913
    outer loop
      vertex 88.00000 35.77778 10.94147
      vertex 90.66667 38.33333 10.22916
      vertex 88.00000 38.33333 9.41730
    endloop
  endfacet
  facet normal -0.115812 0.071416 0.990700
    outer loop
      vertex 90.66667 35.77778 11.49493
      vertex 93.33333 35.77778 11.80666
      vertex 93.33333 38.33333 11.62244
    endloop
  endfacet
  facet normal -0.424024 0.401967 0.811558
    outer loop
      vertex 90.66667 35.77778 11.49493
      vertex 93.33333 38.33333 11.62244
      vertex 90.66667 38.33333 10.22916
    endloop
  endfacet
  facet normal -0.007007 -0.123732 0.992291
    outer loop
      vertex 93.33333 35.77778 11.80666
      vertex 96.00000 35.77778 11.82549
      vertex 96.00000 38.33333 12.14415
    endloop
  endfacet
  facet normal -0.191522 0.070569 0.978948
    outer loop
      vertex 93.33333 35.77778 11.80666
      vertex 96.00000 38.33333 12.14415
      vertex 93.33333 38.33333 11.62244
    endloop
  endfacet
  facet normal -0.102883 -0.151396 0.983104
    outer loop
      vertex 0.00000 38.33333 12.14415
      vertex 2.66667 38.33333 12.42322
      vertex 2.66667 40.88889 12.81677
    endloop
  endfacet
  facet normal -0.296182 0.058137 0.953360
    outer loop
      vertex 0.00000 38.33333 12.14415
      vertex 2.66667 40.88889 12.81677
      vertex 0.00000 40.88889 11.98831
    endloop
  endfacet
  facet normal 0.551337 -0.218267 0.805225
    outer loop
      vertex 2.66667 38.33333 12.42322
      vertex 5.33333 38.33333 10.59736
      vertex 5.33333 40.88889 11.29008
    endloop
  endfacet
  facet normal 0.492468 -0.132467 0.860191
    outer loop
      vertex 2.66667 38.33333 12.42322
      vertex 5.33333 40.88889 11.29008
      vertex 2.66667 40.88889 12.81677
    endloop
  endfacet
  facet normal 0.266350 -0.215643 0.939445
    outer loop
      vertex 5.33333 38.33333 10.59736
      vertex 8.00000 38.33333 9.84131
      vertex 8.00000 40.88889 10.42792
    endloop
  endfacet
  facet normal 0.297883 -0.249746 0.921354
    outer loop
      vertex 5.33333 38.33333 10.59736
      vertex 8.00000 40.88889 10.42792
      vertex 5.33333 40.88889 11.29008
    endloop
  endfacet
  facet normal -0.039507 -0.105835 0.993599
    outer loop
      vertex 8.00000 38.33333 9.84131
      vertex 10.66667 38.33333 9.94734
      vertex 10.66667 40.88889 10.21955
    endloop
  endfacet
  facet normal 0.075938 -0.223078 0.971838
    outer loop
      vertex 8.00000 38.33333 9.84131
      vertex 10.66667 40.88889 10.21955
      vertex 8.00000 40.88889 10.42792
    endloop
  endfacet
  facet normal 0.032986 -0.112210 0.993137
    outer loop
      vertex 10.66667 38.33333 9.94734
      vertex 13.33333 38.33333 9.85877
      vertex 13.33333 40.88889 10.14751
    endloop
  endfacet
  facet normal 0.026853 -0.105879 0.994016
    outer loop
      vertex 10.66667 38.33333 9.94734
      vertex 13.33333 40.88889 10.14751
      vertex 10.66667 40.88889 10.21955
    endloop
  endfacet
  facet normal 0.388125 0.007822 0.921574
    outer loop
      vertex 13.33333 38.33333 9.85877
      vertex 16.00000 38.33333 8.73569
      vertex 16.00000 40.88889 8.71400
    endloop
  endfacet
  facet normal 0.471161 -0.099028 0.876471
    outer loop
      vertex 13.33333 38.33333 9.85877
      vertex 16.00000 40.88889 8.71400
      vertex 13.33333 40.88889 10.14751
    endloop
  endfacet
  facet normal 0.112801 -0.208526 0.971490
    outer loop
      vertex 16.00000 38.33333 8.73569
      vertex 18.66667 38.33333 8.42606
      vertex 18.66667 40.88889 8.97460
    endloop
  endfacet
  facet normal -0.097258 0.008447 0.995223
    outer loop
      vertex 16.00000 38.33333 8.73569
      vertex 18.66667 40.88889 8.97460
      vertex 16.00000 40.88889 8.71400
    endloop
  endfacet
  facet normal 0.136864 -0.183677 0.973412
    outer loop
      vertex 18.66667 38.33333 8.42606
      vertex 21.33333 38.33333 8.05112
      vertex 21.33333 40.88889 8.53334
    endloop
  endfacet
  facet normal 0.159711 -0.207172 0.965180
    outer loop
      vertex 18.66667 38.33333 8.42606
      vertex 21.33333 40.88889 8.53334
      vertex 18.66667 40.88889 8.97460
    endloop
  endfacet
  facet normal -0.151680 0.060321 0.986587
    outer loop
      vertex 21.33333 38.33333 8.05112
      vertex 24.00000 38.33333 8.46110
      vertex 24.00000 40.88889 8.30485
    endloop
  endfacet
  facet normal 0.083901 -0.184769 0.979194
    outer loop
      vertex 21.33333 38.33333 8.05112
      vertex 24.00000 40.88889 8.30485
      vertex 21.33333 40.88889 8.53334
    endloop
  endfacet
  facet normal -0.331883 0.270176 0.903802
    outer loop
      vertex 24.00000 38.33333 8.46110
      vertex 26.66667 38.33333 9.44032
      vertex 26.66667 40.88889 8.67638
    endloop
  endfacet
  facet normal -0.137738 0.060446 0.988623
    outer loop
      vertex 24.00000 38.33333 8.46110
      vertex 26.66667 40.88889 8.67638
      vertex 24.00000 40.88889 8.30485
    endloop
  endfacet
  facet normal -0.298630 0.288255 0.909796
    outer loop
      vertex 26.66667 38.33333 9.44032
      vertex 29.33333 38.33333 10.31562
      vertex 29.33333 40.88889 9.50593
    endloop
  endfacet
  facet normal -0.285633 0.274477 0.918192
    outer loop
      vertex 26.66667 38.33333 9.44032
      vertex 29.33333 40.88889 9.50593
      vertex 26.66667 40.88889 8.67638
    endloop
  endfacet
  facet normal -0.594279 0.323697 0.736242
    outer loop
      vertex 29.33333 38.33333 10.31562
      vertex 32.00000 38.33333 12.46810
      vertex 32.00000 40.88889 11.34452
    endloop
  endfacet
  facet normal -0.549252 0.252400 0.796629
    outer loop
      vertex 29.33333 38.33333 10.31562
      vertex 32.00000 40.88889 11.34452
      vertex 29.33333 40.88889 9.50593
    endloop
  endfacet
  facet normal -0.246579 0.211293 0.945809
    outer loop
      vertex 32.00000 38.33333 12.46810
      vertex 34.66667 38.33333 13.16332
      vertex 34.66667 40.88889 12.59241
    endloop
  endfacet
  facet normal -0.393773 0.369961 0.841470
    outer loop
      vertex 32.00000 38.33333 12.46810
      vertex 34.66667 40.88889 12.59241
      vertex 32.00000 40.88889 11.34452
    endloop
  endfacet
  facet normal 0.272412 -0.161591 0.948515
    outer loop
      vertex 34.66667 38.33333 13.16332
      vertex 37.33333 38.33333 12.39746
      vertex 37.33333 40.88889 12.83283
    endloop
  endfacet
  facet normal -0.087650 0.217186 0.972187
    outer loop
      vertex 34.66667 38.33333 13.16332
      vertex 37.33333 40.88889 12.83283
      vertex 34.66667 40.88889 12.59241
    endloop
  endfacet
  facet normal 0.537535 -0.324436 0.778330
    outer loop
      vertex 37.33333 38.33333 12.39746
      vertex 40.00000 38.33333 10.55579
      vertex 40.00000 40.88889 11.62104
    endloop
  endfacet
  facet normal 0.408821 -0.153267 0.899653
    outer loop
      vertex 37.33333 38.33333 12.39746
      vertex 40.00000 40.88889 11.62104
      vertex 37.33333 40.88889 12.83283
    endloop
  endfacet
  facet normal 0.155289 -0.444947 0.881991
    outer loop
      vertex 40.00000 38.33333 10.55579
      vertex 42.66667 38.33333 10.08628
      vertex 42.66667 40.88889 11.37551
    endloop
  endfacet
  facet normal 0.084681 -0.383367 0.919706
    outer loop
      vertex 40.00000 38.33333 10.55579
      vertex 42.66667 40.88889 11.37551
      vertex 40.00000 40.88889 11.62104
    endloop
  endfacet
  facet normal 0.576606 -0.258443 0.775069
    outer loop
      vertex 42.66667 38.33333 10.08628
      vertex 45.33333 38.33333 8.10244
      vertex 45.33333 40.88889 8.95458
    endloop
  endfacet
  facet normal 0.629679 -0.349904 0.693593
    outer loop
      vertex 42.66667 38.33333 10.08628
      vertex 45.33333 40.88889 8.95458
      vertex 42.66667 40.88889 11.37551
    endloop
  endfacet
  facet normal 0.170901 0.020387 0.985077
    outer loop
      vertex 45.33333 38.33333 8.10244
      vertex 48.00000 38.33333 7.63980
      vertex 48.00000 40.88889 7.58691
    endloop
  endfacet
  facet normal 0.437505 -0.284443 0.853043
    outer loop
      vertex 45.33333 38.33333 8.10244
      vertex 48.00000 40.88889 7.58691
      vertex 45.33333 40.88889 8.95458
    endloop
  endfacet
  facet normal -0.034211 0.102932 0.994100
    outer loop
      vertex 48.00000 38.33333 7.63980
      vertex 50.66667 38.33333 7.73157
      vertex 50.66667 40.88889 7.46696
    endloop
  endfacet
  facet normal 0.044926 0.020671 0.998776
    outer loop
      vertex 48.00000 38.33333 7.63980
      vertex 50.66667 40.88889 7.46696
      vertex 48.00000 40.88889 7.58691
    endloop
  endfacet
  facet normal -0.462475 0.178650 0.868447
    outer loop
      vertex 50.66667 38.33333 7.73157
      vertex 53.33333 38.33333 9.15165
      vertex 53.33333 40.88889 8.62594
    endloop
  endfacet
  facet normal -0.396814 0.094536 0.913018
    outer loop
      vertex 50.66667 38.33333 7.73157
      vertex 53.33333 40.88889 8.62594
      vertex 50.66667 40.88889 7.46696
    endloop
  endfacet
  facet normal -0.245272 0.299705 0.921965
    outer loop
      vertex 53.33333 38.33333 9.15165
      vertex 56.00000 38.33333 9.86107
      vertex 56.00000 40.88889 9.03033
    endloop
  endfacet
  facet normal -0.146924 0.199306 0.968860
    outer loop
      vertex 53.33333 38.33333 9.15165
      vertex 56.00000 40.88889 9.03033
      vertex 53.33333 40.88889 8.62594
    endloop
  endfacet
  facet normal -0.236305 0.156114 0.959056
    outer loop
      vertex 56.00000 38.33333 9.86107
      vertex 58.66667 38.33333 10.51812
      vertex 58.66667 40.88889 10.10213
    endloop
  endfacet
  facet normal -0.357042 0.288771 0.888331
    outer loop
      vertex 56.00000 38.33333 9.86107
      vertex 58.66667 40.88889 10.10213
      vertex 56.00000 40.88889 9.03033
    endloop
  endfacet
  facet normal 0.127744 0.009877 0.991758
    outer loop
      vertex 58.66667 38.33333 10.51812
      vertex 61.33333 38.33333 10.17464
      vertex 61.33333 40.88889 10.14919
    endloop
  endfacet
  facet normal -0.017416 0.160639 0.986859
    outer loop
      vertex 58.66667 38.33333 10.51812
      vertex 61.33333 40.88889 10.14919
      vertex 58.66667 40.88889 10.10213
    endloop
  endfacet
  facet normal -0.371700 0.027306 0.927951
    outer loop
      vertex 61.33333 38.33333 10.17464
      vertex 64.00000 38.33333 11.24280
      vertex 64.00000 40.88889 11.16760
    endloop
  endfacet
  facet normal -0.356756 0.009303 0.934151
    outer loop
      vertex 61.33333 38.33333 10.17464
      vertex 64.00000 40.88889 11.16760
      vertex 61.33333 40.88889 10.14919
    endloop
  endfacet
  facet normal -0.268736 0.204803 0.941189
    outer loop
      vertex 64.00000 38.33333 11.24280
      vertex 66.66667 38.33333 12.00421
      vertex 66.66667 40.88889 11.44812
    endloop
  endfacet
  facet normal -0.104573 0.029252 0.994087
    outer loop
      vertex 64.00000 38.33333 11.24280
      vertex 66.66667 40.88889 11.44812
      vertex 64.00000 40.88889 11.16760
    endloop
  endfacet
  facet normal 0.141195 0.108602 0.984007
    outer loop
      vertex 66.66667 38.33333 12.00421
      vertex 69.33333 38.33333 11.62157
      vertex 69.33333 40.88889 11.33952
    endloop
  endfacet
  facet normal 0.039762 0.212456 0.976361
    outer loop
      vertex 66.66667 38.33333 12.00421
      vertex 69.33333 40.88889 11.33952
      vertex 66.66667 40.88889 11.44812
    endloop
  endfacet
  facet normal 0.003168 0.070260 0.997524
    outer loop
      vertex 69.33333 38.33333 11.62157
      vertex 72.00000 38.33333 11.61310
      vertex 72.00000 40.88889 11.43310
    endloop
  endfacet
  facet normal -0.034859 0.109634 0.993361
    outer loop
      vertex 69.33333 38.33333 11.62157
      vertex 72.00000 40.88889 11.43310
      vertex 69.33333 40.88889 11.33952
    endloop
  endfacet
  facet normal 0.119599 -0.250512 0.960697
    outer loop
      vertex 72.00000 38.33333 11.61310
      vertex 74.66667 38.33333 11.28112
      vertex 74.66667 40.88889 11.94751
    endloop
  endfacet
  facet normal -0.188960 0.068995 0.979558
    outer loop
      vertex 72.00000 38.33333 11.61310
      vertex 74.66667 40.88889 11.94751
      vertex 72.00000 40.88889 11.43310
    endloop
  endfacet
  facet normal 0.489814 -0.287358 0.823109
    outer loop
      vertex 74.66667 38.33333 11.28112
      vertex 77.33333 38.33333 9.69425
      vertex 77.33333 40.88889 10.58643
    endloop
  endfacet
  facet normal 0.442826 -0.226235 0.867596
    outer loop
      vertex 74.66667 38.33333 11.28112
      vertex 77.33333 40.88889 10.58643
      vertex 74.66667 40.88889 11.94751
    endloop
  endfacet
  facet normal 0.620143 -0.277353 0.733824
    outer loop
      vertex 77.33333 38.33333 9.69425
      vertex 80.00000 38.33333 7.44069
      vertex 80.00000 40.88889 8.40658
    endloop
  endfacet
  facet normal 0.610970 -0.260933 0.747416
    outer loop
      vertex 77.33333 38.33333 9.69425
      vertex 80.00000 40.88889 8.40658
      vertex 77.33333 40.88889 10.58643
    endloop
  endfacet
  facet normal 0.149018 -0.173060 0.973573
    outer loop
      vertex 80.00000 38.33333 7.44069
      vertex 82.66667 38.33333 7.03252
      vertex 82.66667 40.88889 7.48679
    endloop
  endfacet
  facet normal 0.307058 -0.336467 0.890228
    outer loop
      vertex 80.00000 38.33333 7.44069
      vertex 82.66667 40.88889 7.48679
      vertex 80.00000 40.88889 8.40658
    endloop
  endfacet
  facet normal -0.101653 0.084713 0.991206
    outer loop
      vertex 82.66667 38.33333 7.03252
      vertex 85.33333 38.33333 7.30600
      vertex 85.33333 40.88889 7.08759
    endloop
  endfacet
  facet normal 0.145815 -0.173143 0.974043
    outer loop
      vertex 82.66667 38.33333 7.03252
      vertex 85.33333 40.88889 7.08759
      vertex 82.66667 40.88889 7.48679
    endloop
  endfacet
  facet normal -0.570904 0.392575 0.721078
    outer loop
      vertex 85.33333 38.33333 7.30600
      vertex 88.00000 38.33333 9.41730
      vertex 88.00000 40.88889 8.02598
    endloop
  endfacet
  facet normal -0.330870 0.080358 0.940249
    outer loop
      vertex 85.33333 38.33333 7.30600
      vertex 88.00000 40.88889 8.02598
      vertex 85.33333 40.88889 7.08759
    endloop
  endfacet
  facet normal -0.253273 0.493738 0.831911
    outer loop
      vertex 88.00000 38.33333 9.41730
      vertex 90.66667 38.33333 10.22916
      vertex 90.66667 40.88889 8.71244
    endloop
  endfacet
  facet normal -0.220521 0.466386 0.856653
    outer loop
      vertex 88.00000 38.33333 9.41730
      vertex 90.66667 40.88889 8.71244
      vertex 88.00000 40.88889 8.02598
    endloop
  endfacet
  facet normal -0.451940 0.218054 0.864987
    outer loop
      vertex 90.66667 38.33333 10.22916
      vertex 93.33333 38.33333 11.62244
      vertex 93.33333 40.88889 10.97821
    endloop
  endfacet
  facet normal -0.589964 0.412095 0.694349
    outer loop
      vertex 90.66667 38.33333 10.22916
      vertex 93.33333 40.88889 10.97821
      vertex 90.66667 40.88889 8.71244
    endloop
  endfacet
  facet normal -0.191658 0.059739 0.979642
    outer loop
      vertex 93.33333 38.33333 11.62244
      vertex 96.00000 38.33333 12.14415
      vertex 96.00000 40.88889 11.98831
    endloop
  endfacet
  facet normal -0.344775 0.229454 0.910209
    outer loop
      vertex 93.33333 38.33333 11.62244
      vertex 96.00000 40.88889 11.98831
      vertex 93.33333 40.88889 10.97821
    endloop
  endfacet
  facet normal -0.296266 0.053097 0.953628
    outer loop
      vertex 0.00000 40.88889 11.98831
      vertex 2.66667 40.88889 12.81677
      vertex 2.66667 43.44444 12.67448
    endloop
  endfacet
  facet normal -0.438609 0.223999 0.870314
    outer loop
      vertex 0.00000 40.88889 11.98831
      vertex 2.66667 43.44444 12.67448
      vertex 0.00000 43.44444 11.33057
    endloop
  endfacet
  facet normal 0.484902 -0.217955 0.846975
    outer loop
      vertex 2.66667 40.88889 12.81677
      vertex 5.33333 40.88889 11.29008
      vertex 5.33333 43.44444 11.94771
    endloop
  endfacet
  facet normal 0.262570 0.053642 0.963421
    outer loop
      vertex 2.66667 40.88889 12.81677
      vertex 5.33333 43.44444 11.94771
      vertex 2.66667 43.44444 12.67448
    endloop
  endfacet
  facet normal 0.289580 -0.337510 0.895673
    outer loop
      vertex 5.33333 40.88889 11.29008
      vertex 8.00000 40.88889 10.42792
      vertex 8.00000 43.44444 11.39091
    endloop
  endfacet
  facet normal 0.198200 -0.244271 0.949236
    outer loop
      vertex 5.33333 40.88889 11.29008
      vertex 8.00000 43.44444 11.39091
      vertex 5.33333 43.44444 11.94771
    endloop
  endfacet
  facet normal 0.076427 -0.193647 0.978090
    outer loop
      vertex 8.00000 40.88889 10.42792
      vertex 10.66667 40.88889 10.21955
      vertex 10.66667 43.44444 10.72551
    endloop
  endfacet
  facet normal 0.227381 -0.343382 0.911256
    outer loop
      vertex 8.00000 40.88889 10.42792
      vertex 10.66667 43.44444 10.72551
      vertex 8.00000 43.44444 11.39091
    endloop
  endfacet
  facet normal 0.026777 -0.129669 0.991196
    outer loop
      vertex 10.66667 40.88889 10.21955
      vertex 13.33333 40.88889 10.14751
      vertex 13.33333 43.44444 10.48183
    endloop
  endfacet
  facet normal 0.089282 -0.193439 0.977041
    outer loop
      vertex 10.66667 40.88889 10.21955
      vertex 13.33333 43.44444 10.48183
      vertex 10.66667 43.44444 10.72551
    endloop
  endfacet
  facet normal 0.473438 0.014560 0.880707
    outer loop
      vertex 13.33333 40.88889 10.14751
      vertex 16.00000 40.88889 8.71400
      vertex 16.00000 43.44444 8.67175
    endloop
  endfacet
  facet normal 0.558358 -0.107612 0.822591
    outer loop
      vertex 13.33333 40.88889 10.14751
      vertex 16.00000 43.44444 8.67175
      vertex 13.33333 43.44444 10.48183
    endloop
  endfacet
  facet normal -0.096450 -0.128914 0.986954
    outer loop
      vertex 16.00000 40.88889 8.71400
      vertex 18.66667 40.88889 8.97460
      vertex 18.66667 43.44444 9.30840
    endloop
  endfacet
  facet normal -0.232187 0.016079 0.972538
    outer loop
      vertex 16.00000 40.88889 8.71400
      vertex 18.66667 43.44444 9.30840
      vertex 16.00000 43.44444 8.67175
    endloop
  endfacet
  facet normal 0.160761 -0.174061 0.971524
    outer loop
      vertex 18.66667 40.88889 8.97460
      vertex 21.33333 40.88889 8.53334
      vertex 21.33333 43.44444 8.99120
    endloop
  endfacet
  facet normal 0.117136 -0.128626 0.984751
    outer loop
      vertex 18.66667 40.88889 8.97460
      vertex 21.33333 43.44444 8.99120
      vertex 18.66667 43.44444 9.30840
    endloop
  endfacet
  facet normal 0.085264 -0.049966 0.995105
    outer loop
      vertex 21.33333 40.88889 8.53334
      vertex 24.00000 40.88889 8.30485
      vertex 24.00000 43.44444 8.43317
    endloop
  endfacet
  facet normal 0.201746 -0.172729 0.964087
    outer loop
      vertex 21.33333 40.88889 8.53334
      vertex 24.00000 43.44444 8.43317
      vertex 21.33333 43.44444 8.99120
    endloop
  endfacet
  facet normal -0.135435 0.191580 0.972088
    outer loop
      vertex 24.00000 40.88889 8.30485
      vertex 26.66667 40.88889 8.67638
      vertex 26.66667 43.44444 8.17273
    endloop
  endfacet
  facet normal 0.097081 -0.049912 0.994024
    outer loop
      vertex 24.00000 40.88889 8.30485
      vertex 26.66667 43.44444 8.17273
      vertex 24.00000 43.44444 8.43317
    endloop
  endfacet
  facet normal -0.291524 0.191834 0.937130
    outer loop
      vertex 26.66667 40.88889 8.67638
      vertex 29.33333 40.88889 9.50593
      vertex 29.33333 43.44444 8.98280
    endloop
  endfacet
  facet normal -0.285628 0.185306 0.940254
    outer loop
      vertex 26.66667 40.88889 8.67638
      vertex 29.33333 43.44444 8.98280
      vertex 26.66667 43.44444 8.17273
    endloop
  endfacet
  facet normal -0.534937 0.334477 0.775866
    outer loop
      vertex 29.33333 40.88889 9.50593
      vertex 32.00000 40.88889 11.34452
      vertex 32.00000 43.44444 10.24282
    endloop
  endfacet
  facet normal -0.420082 0.181992 0.889050
    outer loop
      vertex 29.33333 40.88889 9.50593
      vertex 32.00000 43.44444 10.24282
      vertex 29.33333 43.44444 8.98280
    endloop
  endfacet
  facet normal -0.396894 0.350905 0.848140
    outer loop
      vertex 32.00000 40.88889 11.34452
      vertex 34.66667 40.88889 12.59241
      vertex 34.66667 43.44444 11.53509
    endloop
  endfacet
  facet normal -0.406570 0.361685 0.838979
    outer loop
      vertex 32.00000 40.88889 11.34452
      vertex 34.66667 43.44444 11.53509
      vertex 32.00000 43.44444 10.24282
    endloop
  endfacet
  facet normal -0.089305 0.104199 0.990539
    outer loop
      vertex 34.66667 40.88889 12.59241
      vertex 37.33333 40.88889 12.83283
      vertex 37.33333 43.44444 12.56400
    endloop
  endfacet
  facet normal -0.335826 0.360103 0.870372
    outer loop
      vertex 34.66667 40.88889 12.59241
      vertex 37.33333 43.44444 12.56400
      vertex 34.66667 43.44444 11.53509
    endloop
  endfacet
  facet normal 0.405223 -0.201499 0.891736
    outer loop
      vertex 37.33333 40.88889 12.83283
      vertex 40.00000 40.88889 11.62104
      vertex 40.00000 43.44444 12.19850
    endloop
  endfacet
  facet normal 0.135061 0.103659 0.985400
    outer loop
      vertex 37.33333 40.88889 12.83283
      vertex 40.00000 43.44444 12.19850
      vertex 37.33333 43.44444 12.56400
    endloop
  endfacet
  facet normal 0.085996 -0.346802 0.933988
    outer loop
      vertex 40.00000 40.88889 11.62104
      vertex 42.66667 40.88889 11.37551
      vertex 42.66667 43.44444 12.32442
    endloop
  endfacet
  facet normal -0.046010 -0.220173 0.974375
    outer loop
      vertex 40.00000 40.88889 11.62104
      vertex 42.66667 43.44444 12.32442
      vertex 40.00000 43.44444 12.19850
    endloop
  endfacet
  facet normal 0.638004 -0.314762 0.702763
    outer loop
      vertex 42.66667 40.88889 11.37551
      vertex 45.33333 40.88889 8.95458
      vertex 45.33333 43.44444 10.09919
    endloop
  endfacet
  facet normal 0.616146 -0.274168 0.738374
    outer loop
      vertex 42.66667 40.88889 11.37551
      vertex 45.33333 43.44444 10.09919
      vertex 42.66667 43.44444 12.32442
    endloop
  endfacet
  facet normal 0.446183 -0.209962 0.869964
    outer loop
      vertex 45.33333 40.88889 8.95458
      vertex 48.00000 40.88889 7.58691
      vertex 48.00000 43.44444 8.20368
    endloop
  endfacet
  facet normal 0.544232 -0.342926 0.765645
    outer loop
      vertex 45.33333 40.88889 8.95458
      vertex 48.00000 43.44444 8.20368
      vertex 45.33333 43.44444 10.09919
    endloop
  endfacet
  facet normal 0.044902 -0.038776 0.998239
    outer loop
      vertex 48.00000 40.88889 7.58691
      vertex 50.66667 40.88889 7.46696
      vertex 50.66667 43.44444 7.56623
    endloop
  endfacet
  facet normal 0.226341 -0.228521 0.946862
    outer loop
      vertex 48.00000 40.88889 7.58691
      vertex 50.66667 43.44444 7.56623
      vertex 48.00000 43.44444 8.20368
    endloop
  endfacet
  facet normal -0.393997 0.151531 0.906535
    outer loop
      vertex 50.66667 40.88889 7.46696
      vertex 53.33333 40.88889 8.62594
      vertex 53.33333 43.44444 8.19877
    endloop
  endfacet
  facet normal -0.230634 -0.037769 0.972307
    outer loop
      vertex 50.66667 40.88889 7.46696
      vertex 53.33333 43.44444 8.19877
      vertex 50.66667 43.44444 7.56623
    endloop
  endfacet
  facet normal -0.140059 0.356881 0.923591
    outer loop
      vertex 53.33333 40.88889 8.62594
      vertex 56.00000 40.88889 9.03033
      vertex 56.00000 43.44444 8.04285
    endloop
  endfacet
  facet normal 0.057574 0.164593 0.984680
    outer loop
      vertex 53.33333 40.88889 8.62594
      vertex 56.00000 43.44444 8.04285
      vertex 53.33333 43.44444 8.19877
    endloop
  endfacet
  facet normal -0.357116 0.288116 0.888514
    outer loop
      vertex 56.00000 40.88889 9.03033
      vertex 58.66667 40.88889 10.10213
      vertex 58.66667 43.44444 9.27345
    endloop
  endfacet
  facet normal -0.395381 0.331064 0.856779
    outer loop
      vertex 56.00000 40.88889 9.03033
      vertex 58.66667 43.44444 9.27345
      vertex 56.00000 43.44444 8.04285
    endloop
  endfacet
  facet normal -0.017624 0.048796 0.998653
    outer loop
      vertex 58.66667 40.88889 10.10213
      vertex 61.33333 40.88889 10.14919
      vertex 61.33333 43.44444 10.02432
    endloop
  endfacet
  facet normal -0.258727 0.297952 0.918850
    outer loop
      vertex 58.66667 40.88889 10.10213
      vertex 61.33333 43.44444 10.02432
      vertex 58.66667 43.44444 9.27345
    endloop
  endfacet
  facet normal -0.356771 0.000391 0.934192
    outer loop
      vertex 61.33333 40.88889 10.14919
      vertex 64.00000 40.88889 11.16760
      vertex 64.00000 43.44444 11.16653
    endloop
  endfacet
  facet normal -0.393334 0.044870 0.918300
    outer loop
      vertex 61.33333 40.88889 10.14919
      vertex 64.00000 43.44444 11.16653
      vertex 61.33333 43.44444 10.02432
    endloop
  endfacet
  facet normal -0.103119 0.168669 0.980264
    outer loop
      vertex 64.00000 40.88889 11.16760
      vertex 66.66667 40.88889 11.44812
      vertex 66.66667 43.44444 11.00840
    endloop
  endfacet
  facet normal 0.059195 0.000418 0.998246
    outer loop
      vertex 64.00000 40.88889 11.16760
      vertex 66.66667 43.44444 11.00840
      vertex 64.00000 43.44444 11.16653
    endloop
  endfacet
  facet normal 0.040557 0.081091 0.995881
    outer loop
      vertex 66.66667 40.88889 11.44812
      vertex 69.33333 40.88889 11.33952
      vertex 69.33333 43.44444 11.13143
    endloop
  endfacet
  facet normal -0.045421 0.169398 0.984501
    outer loop
      vertex 66.66667 40.88889 11.44812
      vertex 69.33333 43.44444 11.13143
      vertex 66.66667 43.44444 11.00840
    endloop
  endfacet
  facet normal -0.034856 0.110414 0.993274
    outer loop
      vertex 69.33333 40.88889 11.33952
      vertex 72.00000 40.88889 11.43310
      vertex 72.00000 43.44444 11.14902
    endloop
  endfacet
  facet normal -0.006574 0.081156 0.996680
    outer loop
      vertex 69.33333 40.88889 11.33952
      vertex 72.00000 43.44444 11.14902
      vertex 69.33333 43.44444 11.13143
    endloop
  endfacet
  facet normal -0.189142 -0.053308 0.980502
    outer loop
      vertex 72.00000 40.88889 11.43310
      vertex 74.66667 40.88889 11.94751
      vertex 74.66667 43.44444 12.08645
    endloop
  endfacet
  facet normal -0.329832 0.104299 0.938260
    outer loop
      vertex 72.00000 40.88889 11.43310
      vertex 74.66667 43.44444 12.08645
      vertex 72.00000 43.44444 11.14902
    endloop
  endfacet
  facet normal 0.445570 -0.198465 0.872971
    outer loop
      vertex 74.66667 40.88889 11.94751
      vertex 77.33333 40.88889 10.58643
      vertex 77.33333 43.44444 11.16742
    endloop
  endfacet
  facet normal 0.325400 -0.051333 0.944182
    outer loop
      vertex 74.66667 40.88889 11.94751
      vertex 77.33333 43.44444 11.16742
      vertex 74.66667 43.44444 12.08645
    endloop
  endfacet
  facet normal 0.601727 -0.309949 0.736109
    outer loop
      vertex 77.33333 40.88889 10.58643
      vertex 80.00000 40.88889 8.40658
      vertex 80.00000 43.44444 9.48263
    endloop
  endfacet
  facet normal 0.524524 -0.188744 0.830211
    outer loop
      vertex 77.33333 40.88889 10.58643
      vertex 80.00000 43.44444 9.48263
      vertex 77.33333 43.44444 11.16742
    endloop
  endfacet
  facet normal 0.311702 -0.293568 0.903692
    outer loop
      vertex 80.00000 40.88889 8.40658
      vertex 82.66667 40.88889 7.48679
      vertex 82.66667 43.44444 8.31697
    endloop
  endfacet
  facet normal 0.373681 -0.359953 0.854866
    outer loop
      vertex 80.00000 40.88889 8.40658
      vertex 82.66667 43.44444 8.31697
      vertex 80.00000 43.44444 9.48263
    endloop
  endfacet
  facet normal 0.144776 -0.209160 0.967105
    outer loop
      vertex 82.66667 40.88889 7.48679
      vertex 85.33333 40.88889 7.08759
      vertex 85.33333 43.44444 7.64029
    endloop
  endfacet
  facet normal 0.234605 -0.300337 0.924531
    outer loop
      vertex 82.66667 40.88889 7.48679
      vertex 85.33333 43.44444 7.64029
      vertex 82.66667 43.44444 8.31697
    endloop
  endfacet
  facet normal -0.318262 0.284136 0.904420
    outer loop
      vertex 85.33333 40.88889 7.08759
      vertex 88.00000 40.88889 8.02598
      vertex 88.00000 43.44444 7.22312
    endloop
  endfacet
  facet normal 0.151147 -0.208959 0.966173
    outer loop
      vertex 85.33333 40.88889 7.08759
      vertex 88.00000 43.44444 7.22312
      vertex 85.33333 43.44444 7.64029
    endloop
  endfacet
  facet normal -0.224868 0.431701 0.873538
    outer loop
      vertex 88.00000 40.88889 8.02598
      vertex 90.66667 40.88889 8.71244
      vertex 90.66667 43.44444 7.44949
    endloop
  endfacet
  facet normal -0.080722 0.298742 0.950914
    outer loop
      vertex 88.00000 40.88889 8.02598
      vertex 90.66667 43.44444 7.44949
      vertex 88.00000 43.44444 7.22312
    endloop
  endfacet
  facet normal -0.621631 0.279836 0.731619
    outer loop
      vertex 90.66667 40.88889 8.71244
      vertex 93.33333 40.88889 10.97821
      vertex 93.33333 43.44444 10.00074
    endloop
  endfacet
  facet normal -0.651034 0.336295 0.680485
    outer loop
      vertex 90.66667 40.88889 8.71244
      vertex 93.33333 43.44444 10.00074
      vertex 90.66667 43.44444 7.44949
    endloop
  endfacet
  facet normal -0.344391 0.234006 0.909195
    outer loop
      vertex 93.33333 40.88889 10.97821
      vertex 96.00000 40.88889 11.98831
      vertex 96.00000 43.44444 11.33057
    endloop
  endfacet
  facet normal -0.422223 0.323843 0.846672
    outer loop
      vertex 93.33333 40.88889 10.97821
      vertex 96.00000 43.44444 11.33057
      vertex 93.33333 43.44444 10.00074
    endloop
  endfacet
  facet normal -0.435075 0.255772 0.863302
    outer loop
      vertex 0.00000 43.44444 11.33057
      vertex 2.66667 43.44444 12.67448
      vertex 2.66667 46.00000 11.91734
    endloop
  endfacet
  facet normal -0.478280 0.310454 0.821503
    outer loop
      vertex 0.00000 43.44444 11.33057
      vertex 2.66667 46.00000 11.91734
      vertex 0.00000 46.00000 10.36480
    endloop
  endfacet
  facet normal 0.262003 -0.084749 0.961339
    outer loop
      vertex 2.66667 43.44444 12.67448
      vertex 5.33333 43.44444 11.94771
      vertex 5.33333 46.00000 12.17300
    endloop
  endfacet
  facet normal -0.091537 0.282874 0.954779
    outer loop
      vertex 2.66667 43.44444 12.67448
      vertex 5.33333 46.00000 12.17300
      vertex 2.66667 46.00000 11.91734
    endloop
  endfacet
  facet normal 0.191706 -0.346816 0.918132
    outer loop
      vertex 5.33333 43.44444 11.94771
      vertex 8.00000 43.44444 11.39091
      vertex 8.00000 46.00000 12.35625
    endloop
  endfacet
  facet normal -0.068293 -0.087611 0.993811
    outer loop
      vertex 5.33333 43.44444 11.94771
      vertex 8.00000 46.00000 12.35625
      vertex 5.33333 46.00000 12.17300
    endloop
  endfacet
  facet normal 0.235110 -0.238578 0.942233
    outer loop
      vertex 8.00000 43.44444 11.39091
      vertex 10.66667 43.44444 10.72551
      vertex 10.66667 46.00000 11.37259
    endloop
  endfacet
  facet normal 0.326199 -0.334042 0.884314
    outer loop
      vertex 8.00000 43.44444 11.39091
      vertex 10.66667 46.00000 11.37259
      vertex 8.00000 46.00000 12.35625
    endloop
  endfacet
  facet normal 0.089825 -0.160239 0.982983
    outer loop
      vertex 10.66667 43.44444 10.72551
      vertex 13.33333 43.44444 10.48183
      vertex 13.33333 46.00000 10.89842
    endloop
  endfacet
  facet normal 0.169869 -0.241891 0.955318
    outer loop
      vertex 10.66667 43.44444 10.72551
      vertex 13.33333 46.00000 10.89842
      vertex 10.66667 46.00000 11.37259
    endloop
  endfacet
  facet normal 0.560413 -0.065515 0.825618
    outer loop
      vertex 13.33333 43.44444 10.48183
      vertex 16.00000 43.44444 8.67175
      vertex 16.00000 46.00000 8.87454
    endloop
  endfacet
  facet normal 0.599522 -0.128769 0.789932
    outer loop
      vertex 13.33333 43.44444 10.48183
      vertex 16.00000 46.00000 8.87454
      vertex 13.33333 46.00000 10.89842
    endloop
  endfacet
  facet normal -0.231794 -0.060338 0.970892
    outer loop
      vertex 16.00000 43.44444 8.67175
      vertex 18.66667 43.44444 9.30840
      vertex 18.66667 46.00000 9.46722
    endloop
  endfacet
  facet normal -0.216313 -0.077231 0.973265
    outer loop
      vertex 16.00000 43.44444 8.67175
      vertex 18.66667 46.00000 9.46722
      vertex 16.00000 46.00000 8.87454
    endloop
  endfacet
  facet normal 0.117637 -0.090163 0.988955
    outer loop
      vertex 18.66667 43.44444 9.30840
      vertex 21.33333 43.44444 8.99120
      vertex 21.33333 46.00000 9.22419
    endloop
  endfacet
  facet normal 0.090587 -0.061772 0.993971
    outer loop
      vertex 18.66667 43.44444 9.30840
      vertex 21.33333 46.00000 9.22419
      vertex 18.66667 46.00000 9.46722
    endloop
  endfacet
  facet normal 0.204321 -0.070056 0.976394
    outer loop
      vertex 21.33333 43.44444 8.99120
      vertex 24.00000 43.44444 8.43317
      vertex 24.00000 46.00000 8.61653
    endloop
  endfacet
  facet normal 0.221304 -0.088542 0.971177
    outer loop
      vertex 21.33333 43.44444 8.99120
      vertex 24.00000 46.00000 8.61653
      vertex 21.33333 46.00000 9.22419
    endloop
  endfacet
  facet normal 0.096113 0.149328 0.984105
    outer loop
      vertex 24.00000 43.44444 8.43317
      vertex 26.66667 43.44444 8.17273
      vertex 26.66667 46.00000 7.78495
    endloop
  endfacet
  facet normal 0.297007 -0.068336 0.952427
    outer loop
      vertex 24.00000 43.44444 8.43317
      vertex 26.66667 46.00000 7.78495
      vertex 24.00000 46.00000 8.61653
    endloop
  endfacet
  facet normal -0.289569 0.086630 0.953229
    outer loop
      vertex 26.66667 43.44444 8.17273
      vertex 29.33333 43.44444 8.98280
      vertex 29.33333 46.00000 8.75055
    endloop
  endfacet
  facet normal -0.337054 0.141244 0.930830
    outer loop
      vertex 26.66667 43.44444 8.17273
      vertex 29.33333 46.00000 8.75055
      vertex 26.66667 46.00000 7.78495
    endloop
  endfacet
  facet normal -0.410329 0.278384 0.868408
    outer loop
      vertex 29.33333 43.44444 8.98280
      vertex 32.00000 43.44444 10.24282
      vertex 32.00000 46.00000 9.42359
    endloop
  endfacet
  facet normal -0.243771 0.087777 0.965852
    outer loop
      vertex 29.33333 43.44444 8.98280
      vertex 32.00000 46.00000 9.42359
      vertex 29.33333 46.00000 8.75055
    endloop
  endfacet
  facet normal -0.403707 0.378168 0.833072
    outer loop
      vertex 32.00000 43.44444 10.24282
      vertex 34.66667 43.44444 11.53509
      vertex 34.66667 46.00000 10.37501
    endloop
  endfacet
  facet normal -0.321692 0.289039 0.901649
    outer loop
      vertex 32.00000 43.44444 10.24282
      vertex 34.66667 46.00000 10.37501
      vertex 32.00000 46.00000 9.42359
    endloop
  endfacet
  facet normal -0.344755 0.287711 0.893513
    outer loop
      vertex 34.66667 43.44444 11.53509
      vertex 37.33333 43.44444 12.56400
      vertex 37.33333 46.00000 11.74111
    endloop
  endfacet
  facet normal -0.422744 0.374597 0.825206
    outer loop
      vertex 34.66667 43.44444 11.53509
      vertex 37.33333 46.00000 11.74111
      vertex 34.66667 46.00000 10.37501
    endloop
  endfacet
  facet normal 0.135762 -0.021240 0.990514
    outer loop
      vertex 37.33333 43.44444 12.56400
      vertex 40.00000 43.44444 12.19850
      vertex 40.00000 46.00000 12.25330
    endloop
  endfacet
  facet normal -0.179846 0.301504 0.936350
    outer loop
      vertex 37.33333 43.44444 12.56400
      vertex 40.00000 46.00000 12.25330
      vertex 37.33333 46.00000 11.74111
    endloop
  endfacet
  facet normal -0.046632 -0.150245 0.987549
    outer loop
      vertex 40.00000 43.44444 12.19850
      vertex 42.66667 43.44444 12.32442
      vertex 42.66667 46.00000 12.71322
    endloop
  endfacet
  facet normal -0.169923 -0.021127 0.985231
    outer loop
      vertex 40.00000 43.44444 12.19850
      vertex 42.66667 46.00000 12.71322
      vertex 40.00000 46.00000 12.25330
    endloop
  endfacet
  facet normal 0.606268 -0.323393 0.726537
    outer loop
      vertex 42.66667 43.44444 12.32442
      vertex 45.33333 43.44444 10.09919
      vertex 45.33333 46.00000 11.23671
    endloop
  endfacet
  facet normal 0.480163 -0.131935 0.867201
    outer loop
      vertex 42.66667 43.44444 12.32442
      vertex 45.33333 46.00000 11.23671
      vertex 42.66667 46.00000 12.71322
    endloop
  endfacet
  facet normal 0.544496 -0.341676 0.766016
    outer loop
      vertex 45.33333 43.44444 10.09919
      vertex 48.00000 43.44444 8.20368
      vertex 48.00000 46.00000 9.34357
    endloop
  endfacet
  facet normal 0.544149 -0.341175 0.766486
    outer loop
      vertex 45.33333 43.44444 10.09919
      vertex 48.00000 46.00000 9.34357
      vertex 45.33333 46.00000 11.23671
    endloop
  endfacet
  facet normal 0.227011 -0.215885 0.949663
    outer loop
      vertex 48.00000 43.44444 8.20368
      vertex 50.66667 43.44444 7.56623
      vertex 50.66667 46.00000 8.14718
    endloop
  endfacet
  facet normal 0.379143 -0.376943 0.845083
    outer loop
      vertex 48.00000 43.44444 8.20368
      vertex 50.66667 46.00000 8.14718
      vertex 48.00000 46.00000 9.34357
    endloop
  endfacet
  facet normal -0.230772 0.015209 0.972889
    outer loop
      vertex 50.66667 43.44444 7.56623
      vertex 53.33333 43.44444 8.19877
      vertex 53.33333 46.00000 8.15882
    endloop
  endfacet
  facet normal -0.004256 -0.221670 0.975112
    outer loop
      vertex 50.66667 43.44444 7.56623
      vertex 53.33333 46.00000 8.15882
      vertex 50.66667 46.00000 8.14718
    endloop
  endfacet
  facet normal 0.055922 0.286593 0.956419
    outer loop
      vertex 53.33333 43.44444 8.19877
      vertex 56.00000 43.44444 8.04285
      vertex 56.00000 46.00000 7.27707
    endloop
  endfacet
  facet normal 0.313904 0.014841 0.949339
    outer loop
      vertex 53.33333 43.44444 8.19877
      vertex 56.00000 46.00000 7.27707
      vertex 53.33333 46.00000 8.15882
    endloop
  endfacet
  facet normal -0.397669 0.315070 0.861737
    outer loop
      vertex 56.00000 43.44444 8.04285
      vertex 58.66667 43.44444 9.27345
      vertex 58.66667 46.00000 8.33908
    endloop
  endfacet
  facet normal -0.356437 0.268189 0.895001
    outer loop
      vertex 56.00000 43.44444 8.04285
      vertex 58.66667 46.00000 8.33908
      vertex 56.00000 46.00000 7.27707
    endloop
  endfacet
  facet normal -0.268462 0.137509 0.953425
    outer loop
      vertex 58.66667 43.44444 9.27345
      vertex 61.33333 43.44444 10.02432
      vertex 61.33333 46.00000 9.65574
    endloop
  endfacet
  facet normal -0.420693 0.311524 0.852039
    outer loop
      vertex 58.66667 43.44444 9.27345
      vertex 61.33333 46.00000 9.65574
      vertex 58.66667 46.00000 8.33908
    endloop
  endfacet
  facet normal -0.393248 0.049466 0.918101
    outer loop
      vertex 61.33333 43.44444 10.02432
      vertex 64.00000 43.44444 11.16653
      vertex 64.00000 46.00000 11.02884
    endloop
  endfacet
  facet normal -0.454071 0.127185 0.881841
    outer loop
      vertex 61.33333 43.44444 10.02432
      vertex 64.00000 46.00000 11.02884
      vertex 61.33333 46.00000 9.65574
    endloop
  endfacet
  facet normal 0.058612 0.139920 0.988427
    outer loop
      vertex 64.00000 43.44444 11.16653
      vertex 66.66667 43.44444 11.00840
      vertex 66.66667 46.00000 10.64664
    endloop
  endfacet
  facet normal 0.141674 0.053258 0.988480
    outer loop
      vertex 64.00000 43.44444 11.16653
      vertex 66.66667 46.00000 10.64664
      vertex 64.00000 46.00000 11.02884
    endloop
  endfacet
  facet normal -0.046080 0.018373 0.998769
    outer loop
      vertex 66.66667 43.44444 11.00840
      vertex 69.33333 43.44444 11.13143
      vertex 69.33333 46.00000 11.08442
    endloop
  endfacet
  facet normal -0.160442 0.138345 0.977302
    outer loop
      vertex 66.66667 43.44444 11.00840
      vertex 69.33333 46.00000 11.08442
      vertex 66.66667 46.00000 10.64664
    endloop
  endfacet
  facet normal -0.006595 0.018548 0.999806
    outer loop
      vertex 69.33333 43.44444 11.13143
      vertex 72.00000 43.44444 11.14902
      vertex 72.00000 46.00000 11.10161
    endloop
  endfacet
  facet normal -0.006445 0.018392 0.999810
    outer loop
      vertex 69.33333 43.44444 11.13143
      vertex 72.00000 46.00000 11.10161
      vertex 69.33333 46.00000 11.08442
    endloop
  endfacet
  facet normal -0.331405 0.037727 0.942734
    outer loop
      vertex 72.00000 43.44444 11.14902
      vertex 74.66667 43.44444 12.08645
      vertex 74.66667 46.00000 11.98418
    endloop
  endfacet
  facet normal -0.314153 0.017609 0.949209
    outer loop
      vertex 72.00000 43.44444 11.14902
      vertex 74.66667 46.00000 11.98418
      vertex 72.00000 46.00000 11.10161
    endloop
  endfacet
  facet normal 0.324851 -0.077463 0.942588
    outer loop
      vertex 74.66667 43.44444 12.08645
      vertex 77.33333 43.44444 11.16742
      vertex 77.33333 46.00000 11.37744
    endloop
  endfacet
  facet normal 0.221689 0.038992 0.974338
    outer loop
      vertex 74.66667 43.44444 12.08645
      vertex 77.33333 46.00000 11.37744
      vertex 74.66667 46.00000 11.98418
    endloop
  endfacet
  facet normal 0.511913 -0.285371 0.810252
    outer loop
      vertex 77.33333 43.44444 11.16742
      vertex 80.00000 43.44444 9.48263
      vertex 80.00000 46.00000 10.38270
    endloop
  endfacet
  facet normal 0.348471 -0.076772 0.934170
    outer loop
      vertex 77.33333 43.44444 11.16742
      vertex 80.00000 46.00000 10.38270
      vertex 77.33333 46.00000 11.37744
    endloop
  endfacet
  facet normal 0.379534 -0.319503 0.868258
    outer loop
      vertex 80.00000 43.44444 9.48263
      vertex 82.66667 43.44444 8.31697
      vertex 82.66667 46.00000 9.25737
    endloop
  endfacet
  facet normal 0.369814 -0.308648 0.876341
    outer loop
      vertex 80.00000 43.44444 9.48263
      vertex 82.66667 46.00000 9.25737
      vertex 80.00000 46.00000 10.38270
    endloop
  endfacet
  facet normal 0.228934 -0.365591 0.902182
    outer loop
      vertex 82.66667 43.44444 8.31697
      vertex 85.33333 43.44444 7.64029
      vertex 85.33333 46.00000 8.67588
    endloop
  endfacet
  facet normal 0.200488 -0.338331 0.919422
    outer loop
      vertex 82.66667 43.44444 8.31697
      vertex 85.33333 46.00000 8.67588
      vertex 82.66667 46.00000 9.25737
    endloop
  endfacet
  facet normal 0.154510 0.025152 0.987671
    outer loop
      vertex 85.33333 43.44444 7.64029
      vertex 88.00000 43.44444 7.22312
      vertex 88.00000 46.00000 7.15804
    endloop
  endfacet
  facet normal 0.466582 -0.332180 0.819731
    outer loop
      vertex 85.33333 43.44444 7.64029
      vertex 88.00000 46.00000 7.15804
      vertex 85.33333 46.00000 8.67588
    endloop
  endfacet
  facet normal -0.081655 0.260886 0.961910
    outer loop
      vertex 88.00000 43.44444 7.22312
      vertex 90.66667 43.44444 7.44949
      vertex 90.66667 46.00000 6.75638
    endloop
  endfacet
  facet normal 0.148895 0.025174 0.988533
    outer loop
      vertex 88.00000 43.44444 7.22312
      vertex 90.66667 46.00000 6.75638
      vertex 88.00000 46.00000 7.15804
    endloop
  endfacet
  facet normal -0.661821 0.288900 0.691759
    outer loop
      vertex 90.66667 43.44444 7.44949
      vertex 93.33333 43.44444 10.00074
      vertex 93.33333 46.00000 8.93346
    endloop
  endfacet
  facet normal -0.618903 0.205604 0.758081
    outer loop
      vertex 90.66667 43.44444 7.44949
      vertex 93.33333 46.00000 8.93346
      vertex 90.66667 46.00000 6.75638
    endloop
  endfacet
  facet normal -0.422751 0.320365 0.847731
    outer loop
      vertex 93.33333 43.44444 10.00074
      vertex 96.00000 43.44444 11.33057
      vertex 96.00000 46.00000 10.36480
    endloop
  endfacet
  facet normal -0.443836 0.345336 0.826893
    outer loop
      vertex 93.33333 43.44444 10.00074
      vertex 96.00000 46.00000 10.36480
      vertex 93.33333 46.00000 8.93346
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 0.00000 0.00000 10.58968
      vertex 0.00000 0.00000 0.00000
      vertex 2.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 0.00000 0.00000 10.58968
      vertex 2.66667 0.00000 0.00000
      vertex 2.66667 0.00000 11.86452
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 2.66667 0.00000 0.00000
      vertex 0.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 2.66667 0.00000 11.86452
      vertex 2.66667 0.00000 0.00000
      vertex 5.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 2.66667 0.00000 11.86452
      vertex 5.33333 0.00000 0.00000
      vertex 5.33333 0.00000 12.09713
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 5.33333 0.00000 0.00000
      vertex 2.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 5.33333 0.00000 12.09713
      vertex 5.33333 0.00000 0.00000
      vertex 8.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 5.33333 0.00000 12.09713
      vertex 8.00000 0.00000 0.00000
      vertex 8.00000 0.00000 12.20968
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 8.00000 0.00000 0.00000
      vertex 5.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 8.00000 0.00000 12.20968
      vertex 8.00000 0.00000 0.00000
      vertex 10.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 8.00000 0.00000 12.20968
      vertex 10.66667 0.00000 0.00000
      vertex 10.66667 0.00000 11.49170
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 10.66667 0.00000 0.00000
      vertex 8.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 10.66667 0.00000 11.49170
      vertex 10.66667 0.00000 0.00000
      vertex 13.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 10.66667 0.00000 11.49170
      vertex 13.33333 0.00000 0.00000
      vertex 13.33333 0.00000 10.56906
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 13.33333 0.00000 0.00000
      vertex 10.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 13.33333 0.00000 10.56906
      vertex 13.33333 0.00000 0.00000
      vertex 16.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 13.33333 0.00000 10.56906
      vertex 16.00000 0.00000 0.00000
      vertex 16.00000 0.00000 9.08389
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 16.00000 0.00000 0.00000
      vertex 13.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 16.00000 0.00000 9.08389
      vertex 16.00000 0.00000 0.00000
      vertex 18.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 16.00000 0.00000 9.08389
      vertex 18.66667 0.00000 0.00000
      vertex 18.66667 0.00000 9.33794
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 18.66667 0.00000 0.00000
      vertex 16.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 18.66667 0.00000 9.33794
      vertex 18.66667 0.00000 0.00000
      vertex 21.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 18.66667 0.00000 9.33794
      vertex 21.33333 0.00000 0.00000
      vertex 21.33333 0.00000 9.25541
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 21.33333 0.00000 0.00000
      vertex 18.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 21.33333 0.00000 9.25541
      vertex 21.33333 0.00000 0.00000
      vertex 24.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 21.33333 0.00000 9.25541
      vertex 24.00000 0.00000 0.00000
      vertex 24.00000 0.00000 8.58172
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 24.00000 0.00000 0.00000
      vertex 21.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 24.00000 0.00000 8.58172
      vertex 24.00000 0.00000 0.00000
      vertex 26.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 24.00000 0.00000 8.58172
      vertex 26.66667 0.00000 0.00000
      vertex 26.66667 0.00000 7.85687
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 26.66667 0.00000 0.00000
      vertex 24.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 26.66667 0.00000 7.85687
      vertex 26.66667 0.00000 0.00000
      vertex 29.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 26.66667 0.00000 7.85687
      vertex 29.33333 0.00000 0.00000
      vertex 29.33333 0.00000 8.57698
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 29.33333 0.00000 0.00000
      vertex 26.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 29.33333 0.00000 8.57698
      vertex 29.33333 0.00000 0.00000
      vertex 32.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 29.33333 0.00000 8.57698
      vertex 32.00000 0.00000 0.00000
      vertex 32.00000 0.00000 9.51832
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 32.00000 0.00000 0.00000
      vertex 29.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 32.00000 0.00000 9.51832
      vertex 32.00000 0.00000 0.00000
      vertex 34.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 32.00000 0.00000 9.51832
      vertex 34.66667 0.00000 0.00000
      vertex 34.66667 0.00000 10.48229
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 34.66667 0.00000 0.00000
      vertex 32.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 34.66667 0.00000 10.48229
      vertex 34.66667 0.00000 0.00000
      vertex 37.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 34.66667 0.00000 10.48229
      vertex 37.33333 0.00000 0.00000
      vertex 37.33333 0.00000 11.66865
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 37.33333 0.00000 0.00000
      vertex 34.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 37.33333 0.00000 11.66865
      vertex 37.33333 0.00000 0.00000
      vertex 40.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 37.33333 0.00000 11.66865
      vertex 40.00000 0.00000 0.00000
      vertex 40.00000 0.00000 12.54559
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 40.00000 0.00000 0.00000
      vertex 37.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 40.00000 0.00000 12.54559
      vertex 40.00000 0.00000 0.00000
      vertex 42.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 40.00000 0.00000 12.54559
      vertex 42.66667 0.00000 0.00000
      vertex 42.66667 0.00000 12.82524
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 42.66667 0.00000 0.00000
      vertex 40.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 42.66667 0.00000 12.82524
      vertex 42.66667 0.00000 0.00000
      vertex 45.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 42.66667 0.00000 12.82524
      vertex 45.33333 0.00000 0.00000
      vertex 45.33333 0.00000 11.27109
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 45.33333 0.00000 0.00000
      vertex 42.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 45.33333 0.00000 11.27109
      vertex 45.33333 0.00000 0.00000
      vertex 48.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 45.33333 0.00000 11.27109
      vertex 48.00000 0.00000 0.00000
      vertex 48.00000 0.00000 9.27776
    endloop
  endfacet
  facet normal 0.000000 -0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 48.00000 0.00000 0.00000
      vertex 45.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 48.00000 0.00000 9.27776
      vertex 48.00000 0.00000 0.00000
      vertex 50.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 48.00000 0.00000 9.27776
      vertex 50.66667 0.00000 0.00000
      vertex 50.66667 0.00000 8.16480
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 50.66667 0.00000 0.00000
      vertex 48.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 50.66667 0.00000 8.16480
      vertex 50.66667 0.00000 0.00000
      vertex 53.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 50.66667 0.00000 8.16480
      vertex 53.33333 0.00000 0.00000
      vertex 53.33333 0.00000 8.05370
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 53.33333 0.00000 0.00000
      vertex 50.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 53.33333 0.00000 8.05370
      vertex 53.33333 0.00000 0.00000
      vertex 56.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 53.33333 0.00000 8.05370
      vertex 56.00000 0.00000 0.00000
      vertex 56.00000 0.00000 7.62365
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 56.00000 0.00000 0.00000
      vertex 53.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 56.00000 0.00000 7.62365
      vertex 56.00000 0.00000 0.00000
      vertex 58.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 56.00000 0.00000 7.62365
      vertex 58.66667 0.00000 0.00000
      vertex 58.66667 0.00000 8.37725
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 58.66667 0.00000 0.00000
      vertex 56.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 58.66667 0.00000 8.37725
      vertex 58.66667 0.00000 0.00000
      vertex 61.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 58.66667 0.00000 8.37725
      vertex 61.33333 0.00000 0.00000
      vertex 61.33333 0.00000 9.68283
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 61.33333 0.00000 0.00000
      vertex 58.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 61.33333 0.00000 9.68283
      vertex 61.33333 0.00000 0.00000
      vertex 64.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 61.33333 0.00000 9.68283
      vertex 64.00000 0.00000 0.00000
      vertex 64.00000 0.00000 10.87219
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 64.00000 0.00000 0.00000
      vertex 61.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 64.00000 0.00000 10.87219
      vertex 64.00000 0.00000 0.00000
      vertex 66.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 64.00000 0.00000 10.87219
      vertex 66.66667 0.00000 0.00000
      vertex 66.66667 0.00000 10.71382
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 66.66667 0.00000 0.00000
      vertex 64.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 66.66667 0.00000 10.71382
      vertex 66.66667 0.00000 0.00000
      vertex 69.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 66.66667 0.00000 10.71382
      vertex 69.33333 0.00000 0.00000
      vertex 69.33333 0.00000 10.88487
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 69.33333 0.00000 0.00000
      vertex 66.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 69.33333 0.00000 10.88487
      vertex 69.33333 0.00000 0.00000
      vertex 72.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 69.33333 0.00000 10.88487
      vertex 72.00000 0.00000 0.00000
      vertex 72.00000 0.00000 11.29016
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 72.00000 0.00000 0.00000
      vertex 69.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 72.00000 0.00000 11.29016
      vertex 72.00000 0.00000 0.00000
      vertex 74.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 72.00000 0.00000 11.29016
      vertex 74.66667 0.00000 0.00000
      vertex 74.66667 0.00000 12.03819
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 74.66667 0.00000 0.00000
      vertex 72.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 74.66667 0.00000 12.03819
      vertex 74.66667 0.00000 0.00000
      vertex 77.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 74.66667 0.00000 12.03819
      vertex 77.33333 0.00000 0.00000
      vertex 77.33333 0.00000 11.48120
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 77.33333 0.00000 0.00000
      vertex 74.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 77.33333 0.00000 11.48120
      vertex 77.33333 0.00000 0.00000
      vertex 80.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 77.33333 0.00000 11.48120
      vertex 80.00000 0.00000 0.00000
      vertex 80.00000 0.00000 10.39363
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 80.00000 0.00000 0.00000
      vertex 77.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 80.00000 0.00000 10.39363
      vertex 80.00000 0.00000 0.00000
      vertex 82.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 80.00000 0.00000 10.39363
      vertex 82.66667 0.00000 0.00000
      vertex 82.66667 0.00000 9.35061
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 82.66667 0.00000 0.00000
      vertex 80.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 82.66667 0.00000 9.35061
      vertex 82.66667 0.00000 0.00000
      vertex 85.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 82.66667 0.00000 9.35061
      vertex 85.33333 0.00000 0.00000
      vertex 85.33333 0.00000 8.52089
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 85.33333 0.00000 0.00000
      vertex 82.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 85.33333 0.00000 8.52089
      vertex 85.33333 0.00000 0.00000
      vertex 88.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 85.33333 0.00000 8.52089
      vertex 88.00000 0.00000 0.00000
      vertex 88.00000 0.00000 7.18684
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 88.00000 0.00000 0.00000
      vertex 85.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 88.00000 0.00000 7.18684
      vertex 88.00000 0.00000 0.00000
      vertex 90.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 88.00000 0.00000 7.18684
      vertex 90.66667 0.00000 0.00000
      vertex 90.66667 0.00000 6.93367
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 90.66667 0.00000 0.00000
      vertex 88.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 90.66667 0.00000 6.93367
      vertex 90.66667 0.00000 0.00000
      vertex 93.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 90.66667 0.00000 6.93367
      vertex 93.33333 0.00000 0.00000
      vertex 93.33333 0.00000 8.80625
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 93.33333 0.00000 0.00000
      vertex 90.66667 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 93.33333 0.00000 8.80625
      vertex 93.33333 0.00000 0.00000
      vertex 96.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 -1.000000 0.000000
    outer loop
      vertex 93.33333 0.00000 8.80625
      vertex 96.00000 0.00000 0.00000
      vertex 96.00000 0.00000 10.58968
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 0.00000 0.00000
      vertex 93.33333 0.00000 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 0.00000 10.58968
      vertex 96.00000 0.00000 0.00000
      vertex 96.00000 2.55556 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 0.00000 10.58968
      vertex 96.00000 2.55556 0.00000
      vertex 96.00000 2.55556 9.44709
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 2.55556 0.00000
      vertex 96.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 2.55556 9.44709
      vertex 96.00000 2.55556 0.00000
      vertex 96.00000 5.11111 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 2.55556 9.44709
      vertex 96.00000 5.11111 0.00000
      vertex 96.00000 5.11111 8.45554
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 5.11111 0.00000
      vertex 96.00000 2.55556 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 5.11111 8.45554
      vertex 96.00000 5.11111 0.00000
      vertex 96.00000 7.66667 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 5.11111 8.45554
      vertex 96.00000 7.66667 0.00000
      vertex 96.00000 7.66667 7.82012
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 7.66667 0.00000
      vertex 96.00000 5.11111 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 7.66667 7.82012
      vertex 96.00000 7.66667 0.00000
      vertex 96.00000 10.22222 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 7.66667 7.82012
      vertex 96.00000 10.22222 0.00000
      vertex 96.00000 10.22222 7.63113
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 10.22222 0.00000
      vertex 96.00000 7.66667 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 10.22222 7.63113
      vertex 96.00000 10.22222 0.00000
      vertex 96.00000 12.77778 0.00000
    endloop
  endfacet
  facet normal 1.000000 -0.000000 0.000000
    outer loop
      vertex 96.00000 10.22222 7.63113
      vertex 96.00000 12.77778 0.00000
      vertex 96.00000 12.77778 7.87343
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 12.77778 0.00000
      vertex 96.00000 10.22222 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 12.77778 7.87343
      vertex 96.00000 12.77778 0.00000
      vertex 96.00000 15.33333 0.00000
    endloop
  endfacet
  facet normal 1.000000 -0.000000 0.000000
    outer loop
      vertex 96.00000 12.77778 7.87343
      vertex 96.00000 15.33333 0.00000
      vertex 96.00000 15.33333 8.44016
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 15.33333 0.00000
      vertex 96.00000 12.77778 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 15.33333 8.44016
      vertex 96.00000 15.33333 0.00000
      vertex 96.00000 17.88889 0.00000
    endloop
  endfacet
  facet normal 1.000000 -0.000000 0.000000
    outer loop
      vertex 96.00000 15.33333 8.44016
      vertex 96.00000 17.88889 0.00000
      vertex 96.00000 17.88889 9.14706
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 17.88889 0.00000
      vertex 96.00000 15.33333 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 17.88889 9.14706
      vertex 96.00000 17.88889 0.00000
      vertex 96.00000 20.44444 0.00000
    endloop
  endfacet
  facet normal 1.000000 -0.000000 0.000000
    outer loop
      vertex 96.00000 17.88889 9.14706
      vertex 96.00000 20.44444 0.00000
      vertex 96.00000 20.44444 9.77982
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 20.44444 0.00000
      vertex 96.00000 17.88889 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 20.44444 9.77982
      vertex 96.00000 20.44444 0.00000
      vertex 96.00000 23.00000 0.00000
    endloop
  endfacet
  facet normal 1.000000 -0.000000 0.000000
    outer loop
      vertex 96.00000 20.44444 9.77982
      vertex 96.00000 23.00000 0.00000
      vertex 96.00000 23.00000 10.18806
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 23.00000 0.00000
      vertex 96.00000 20.44444 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 23.00000 10.18806
      vertex 96.00000 23.00000 0.00000
      vertex 96.00000 25.55556 0.00000
    endloop
  endfacet
  facet normal 1.000000 -0.000000 0.000000
    outer loop
      vertex 96.00000 23.00000 10.18806
      vertex 96.00000 25.55556 0.00000
      vertex 96.00000 25.55556 10.37639
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 25.55556 0.00000
      vertex 96.00000 23.00000 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 25.55556 10.37639
      vertex 96.00000 25.55556 0.00000
      vertex 96.00000 28.11111 0.00000
    endloop
  endfacet
  facet normal 1.000000 -0.000000 0.000000
    outer loop
      vertex 96.00000 25.55556 10.37639
      vertex 96.00000 28.11111 0.00000
      vertex 96.00000 28.11111 10.50778
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 28.11111 0.00000
      vertex 96.00000 25.55556 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 28.11111 10.50778
      vertex 96.00000 28.11111 0.00000
      vertex 96.00000 30.66667 0.00000
    endloop
  endfacet
  facet normal 1.000000 -0.000000 0.000000
    outer loop
      vertex 96.00000 28.11111 10.50778
      vertex 96.00000 30.66667 0.00000
      vertex 96.00000 30.66667 10.78399
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 30.66667 0.00000
      vertex 96.00000 28.11111 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 30.66667 10.78399
      vertex 96.00000 30.66667 0.00000
      vertex 96.00000 33.22222 0.00000
    endloop
  endfacet
  facet normal 1.000000 -0.000000 0.000000
    outer loop
      vertex 96.00000 30.66667 10.78399
      vertex 96.00000 33.22222 0.00000
      vertex 96.00000 33.22222 11.27394
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 33.22222 0.00000
      vertex 96.00000 30.66667 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 33.22222 11.27394
      vertex 96.00000 33.22222 0.00000
      vertex 96.00000 35.77778 0.00000
    endloop
  endfacet
  facet normal 1.000000 -0.000000 0.000000
    outer loop
      vertex 96.00000 33.22222 11.27394
      vertex 96.00000 35.77778 0.00000
      vertex 96.00000 35.77778 11.82549
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 35.77778 0.00000
      vertex 96.00000 33.22222 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 35.77778 11.82549
      vertex 96.00000 35.77778 0.00000
      vertex 96.00000 38.33333 0.00000
    endloop
  endfacet
  facet normal 1.000000 -0.000000 0.000000
    outer loop
      vertex 96.00000 35.77778 11.82549
      vertex 96.00000 38.33333 0.00000
      vertex 96.00000 38.33333 12.14415
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 38.33333 0.00000
      vertex 96.00000 35.77778 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 38.33333 12.14415
      vertex 96.00000 38.33333 0.00000
      vertex 96.00000 40.88889 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 38.33333 12.14415
      vertex 96.00000 40.88889 0.00000
      vertex 96.00000 40.88889 11.98831
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 40.88889 0.00000
      vertex 96.00000 38.33333 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 40.88889 11.98831
      vertex 96.00000 40.88889 0.00000
      vertex 96.00000 43.44444 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 40.88889 11.98831
      vertex 96.00000 43.44444 0.00000
      vertex 96.00000 43.44444 11.33057
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 43.44444 0.00000
      vertex 96.00000 40.88889 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 43.44444 11.33057
      vertex 96.00000 43.44444 0.00000
      vertex 96.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 1.000000 0.000000 0.000000
    outer loop
      vertex 96.00000 43.44444 11.33057
      vertex 96.00000 46.00000 0.00000
      vertex 96.00000 46.00000 10.36480
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 96.00000 46.00000 0.00000
      vertex 96.00000 43.44444 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 96.00000 46.00000 10.36480
      vertex 96.00000 46.00000 0.00000
      vertex 93.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 96.00000 46.00000 10.36480
      vertex 93.33333 46.00000 0.00000
      vertex 93.33333 46.00000 8.93346
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 93.33333 46.00000 0.00000
      vertex 96.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 93.33333 46.00000 8.93346
      vertex 93.33333 46.00000 0.00000
      vertex 90.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 93.33333 46.00000 8.93346
      vertex 90.66667 46.00000 0.00000
      vertex 90.66667 46.00000 6.75638
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 90.66667 46.00000 0.00000
      vertex 93.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 90.66667 46.00000 6.75638
      vertex 90.66667 46.00000 0.00000
      vertex 88.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 90.66667 46.00000 6.75638
      vertex 88.00000 46.00000 0.00000
      vertex 88.00000 46.00000 7.15804
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 88.00000 46.00000 0.00000
      vertex 90.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 88.00000 46.00000 7.15804
      vertex 88.00000 46.00000 0.00000
      vertex 85.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 88.00000 46.00000 7.15804
      vertex 85.33333 46.00000 0.00000
      vertex 85.33333 46.00000 8.67588
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 85.33333 46.00000 0.00000
      vertex 88.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 85.33333 46.00000 8.67588
      vertex 85.33333 46.00000 0.00000
      vertex 82.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 85.33333 46.00000 8.67588
      vertex 82.66667 46.00000 0.00000
      vertex 82.66667 46.00000 9.25737
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 82.66667 46.00000 0.00000
      vertex 85.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 82.66667 46.00000 9.25737
      vertex 82.66667 46.00000 0.00000
      vertex 80.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 82.66667 46.00000 9.25737
      vertex 80.00000 46.00000 0.00000
      vertex 80.00000 46.00000 10.38270
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 80.00000 46.00000 0.00000
      vertex 82.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 80.00000 46.00000 10.38270
      vertex 80.00000 46.00000 0.00000
      vertex 77.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 80.00000 46.00000 10.38270
      vertex 77.33333 46.00000 0.00000
      vertex 77.33333 46.00000 11.37744
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 77.33333 46.00000 0.00000
      vertex 80.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 77.33333 46.00000 11.37744
      vertex 77.33333 46.00000 0.00000
      vertex 74.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 77.33333 46.00000 11.37744
      vertex 74.66667 46.00000 0.00000
      vertex 74.66667 46.00000 11.98418
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 74.66667 46.00000 0.00000
      vertex 77.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 74.66667 46.00000 11.98418
      vertex 74.66667 46.00000 0.00000
      vertex 72.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 74.66667 46.00000 11.98418
      vertex 72.00000 46.00000 0.00000
      vertex 72.00000 46.00000 11.10161
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 72.00000 46.00000 0.00000
      vertex 74.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 72.00000 46.00000 11.10161
      vertex 72.00000 46.00000 0.00000
      vertex 69.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 72.00000 46.00000 11.10161
      vertex 69.33333 46.00000 0.00000
      vertex 69.33333 46.00000 11.08442
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 69.33333 46.00000 0.00000
      vertex 72.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 69.33333 46.00000 11.08442
      vertex 69.33333 46.00000 0.00000
      vertex 66.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 69.33333 46.00000 11.08442
      vertex 66.66667 46.00000 0.00000
      vertex 66.66667 46.00000 10.64664
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 66.66667 46.00000 0.00000
      vertex 69.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 66.66667 46.00000 10.64664
      vertex 66.66667 46.00000 0.00000
      vertex 64.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 66.66667 46.00000 10.64664
      vertex 64.00000 46.00000 0.00000
      vertex 64.00000 46.00000 11.02884
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 64.00000 46.00000 0.00000
      vertex 66.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 64.00000 46.00000 11.02884
      vertex 64.00000 46.00000 0.00000
      vertex 61.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 64.00000 46.00000 11.02884
      vertex 61.33333 46.00000 0.00000
      vertex 61.33333 46.00000 9.65574
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 61.33333 46.00000 0.00000
      vertex 64.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 61.33333 46.00000 9.65574
      vertex 61.33333 46.00000 0.00000
      vertex 58.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 61.33333 46.00000 9.65574
      vertex 58.66667 46.00000 0.00000
      vertex 58.66667 46.00000 8.33908
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 58.66667 46.00000 0.00000
      vertex 61.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 58.66667 46.00000 8.33908
      vertex 58.66667 46.00000 0.00000
      vertex 56.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 58.66667 46.00000 8.33908
      vertex 56.00000 46.00000 0.00000
      vertex 56.00000 46.00000 7.27707
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 56.00000 46.00000 0.00000
      vertex 58.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 56.00000 46.00000 7.27707
      vertex 56.00000 46.00000 0.00000
      vertex 53.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 56.00000 46.00000 7.27707
      vertex 53.33333 46.00000 0.00000
      vertex 53.33333 46.00000 8.15882
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 53.33333 46.00000 0.00000
      vertex 56.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 53.33333 46.00000 8.15882
      vertex 53.33333 46.00000 0.00000
      vertex 50.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 53.33333 46.00000 8.15882
      vertex 50.66667 46.00000 0.00000
      vertex 50.66667 46.00000 8.14718
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 50.66667 46.00000 0.00000
      vertex 53.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 50.66667 46.00000 8.14718
      vertex 50.66667 46.00000 0.00000
      vertex 48.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 50.66667 46.00000 8.14718
      vertex 48.00000 46.00000 0.00000
      vertex 48.00000 46.00000 9.34357
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 48.00000 46.00000 0.00000
      vertex 50.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 48.00000 46.00000 9.34357
      vertex 48.00000 46.00000 0.00000
      vertex 45.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 48.00000 46.00000 9.34357
      vertex 45.33333 46.00000 0.00000
      vertex 45.33333 46.00000 11.23671
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 45.33333 46.00000 0.00000
      vertex 48.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 45.33333 46.00000 11.23671
      vertex 45.33333 46.00000 0.00000
      vertex 42.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 45.33333 46.00000 11.23671
      vertex 42.66667 46.00000 0.00000
      vertex 42.66667 46.00000 12.71322
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 42.66667 46.00000 0.00000
      vertex 45.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 42.66667 46.00000 12.71322
      vertex 42.66667 46.00000 0.00000
      vertex 40.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 42.66667 46.00000 12.71322
      vertex 40.00000 46.00000 0.00000
      vertex 40.00000 46.00000 12.25330
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 40.00000 46.00000 0.00000
      vertex 42.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 40.00000 46.00000 12.25330
      vertex 40.00000 46.00000 0.00000
      vertex 37.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 40.00000 46.00000 12.25330
      vertex 37.33333 46.00000 0.00000
      vertex 37.33333 46.00000 11.74111
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 37.33333 46.00000 0.00000
      vertex 40.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 37.33333 46.00000 11.74111
      vertex 37.33333 46.00000 0.00000
      vertex 34.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 37.33333 46.00000 11.74111
      vertex 34.66667 46.00000 0.00000
      vertex 34.66667 46.00000 10.37501
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 34.66667 46.00000 0.00000
      vertex 37.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 34.66667 46.00000 10.37501
      vertex 34.66667 46.00000 0.00000
      vertex 32.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 34.66667 46.00000 10.37501
      vertex 32.00000 46.00000 0.00000
      vertex 32.00000 46.00000 9.42359
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 32.00000 46.00000 0.00000
      vertex 34.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 32.00000 46.00000 9.42359
      vertex 32.00000 46.00000 0.00000
      vertex 29.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 32.00000 46.00000 9.42359
      vertex 29.33333 46.00000 0.00000
      vertex 29.33333 46.00000 8.75055
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 29.33333 46.00000 0.00000
      vertex 32.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 29.33333 46.00000 8.75055
      vertex 29.33333 46.00000 0.00000
      vertex 26.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 29.33333 46.00000 8.75055
      vertex 26.66667 46.00000 0.00000
      vertex 26.66667 46.00000 7.78495
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 26.66667 46.00000 0.00000
      vertex 29.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 26.66667 46.00000 7.78495
      vertex 26.66667 46.00000 0.00000
      vertex 24.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 26.66667 46.00000 7.78495
      vertex 24.00000 46.00000 0.00000
      vertex 24.00000 46.00000 8.61653
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 24.00000 46.00000 0.00000
      vertex 26.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 24.00000 46.00000 8.61653
      vertex 24.00000 46.00000 0.00000
      vertex 21.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 24.00000 46.00000 8.61653
      vertex 21.33333 46.00000 0.00000
      vertex 21.33333 46.00000 9.22419
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 21.33333 46.00000 0.00000
      vertex 24.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 21.33333 46.00000 9.22419
      vertex 21.33333 46.00000 0.00000
      vertex 18.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 21.33333 46.00000 9.22419
      vertex 18.66667 46.00000 0.00000
      vertex 18.66667 46.00000 9.46722
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 18.66667 46.00000 0.00000
      vertex 21.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 18.66667 46.00000 9.46722
      vertex 18.66667 46.00000 0.00000
      vertex 16.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 18.66667 46.00000 9.46722
      vertex 16.00000 46.00000 0.00000
      vertex 16.00000 46.00000 8.87454
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 16.00000 46.00000 0.00000
      vertex 18.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 16.00000 46.00000 8.87454
      vertex 16.00000 46.00000 0.00000
      vertex 13.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 16.00000 46.00000 8.87454
      vertex 13.33333 46.00000 0.00000
      vertex 13.33333 46.00000 10.89842
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 13.33333 46.00000 0.00000
      vertex 16.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 13.33333 46.00000 10.89842
      vertex 13.33333 46.00000 0.00000
      vertex 10.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 13.33333 46.00000 10.89842
      vertex 10.66667 46.00000 0.00000
      vertex 10.66667 46.00000 11.37259
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 10.66667 46.00000 0.00000
      vertex 13.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 10.66667 46.00000 11.37259
      vertex 10.66667 46.00000 0.00000
      vertex 8.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 10.66667 46.00000 11.37259
      vertex 8.00000 46.00000 0.00000
      vertex 8.00000 46.00000 12.35625
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 8.00000 46.00000 0.00000
      vertex 10.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 8.00000 46.00000 12.35625
      vertex 8.00000 46.00000 0.00000
      vertex 5.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 8.00000 46.00000 12.35625
      vertex 5.33333 46.00000 0.00000
      vertex 5.33333 46.00000 12.17300
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 5.33333 46.00000 0.00000
      vertex 8.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 5.33333 46.00000 12.17300
      vertex 5.33333 46.00000 0.00000
      vertex 2.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 5.33333 46.00000 12.17300
      vertex 2.66667 46.00000 0.00000
      vertex 2.66667 46.00000 11.91734
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 2.66667 46.00000 0.00000
      vertex 5.33333 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 2.66667 46.00000 11.91734
      vertex 2.66667 46.00000 0.00000
      vertex 0.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal 0.000000 1.000000 0.000000
    outer loop
      vertex 2.66667 46.00000 11.91734
      vertex 0.00000 46.00000 0.00000
      vertex 0.00000 46.00000 10.36480
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 46.00000 0.00000
      vertex 2.66667 46.00000 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 46.00000 10.36480
      vertex 0.00000 46.00000 0.00000
      vertex 0.00000 43.44444 0.00000
    endloop
  endfacet
  facet normal -1.000000 -0.000000 0.000000
    outer loop
      vertex 0.00000 46.00000 10.36480
      vertex 0.00000 43.44444 0.00000
      vertex 0.00000 43.44444 11.33057
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 43.44444 0.00000
      vertex 0.00000 46.00000 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 43.44444 11.33057
      vertex 0.00000 43.44444 0.00000
      vertex 0.00000 40.88889 0.00000
    endloop
  endfacet
  facet normal -1.000000 -0.000000 0.000000
    outer loop
      vertex 0.00000 43.44444 11.33057
      vertex 0.00000 40.88889 0.00000
      vertex 0.00000 40.88889 11.98831
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 40.88889 0.00000
      vertex 0.00000 43.44444 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 40.88889 11.98831
      vertex 0.00000 40.88889 0.00000
      vertex 0.00000 38.33333 0.00000
    endloop
  endfacet
  facet normal -1.000000 -0.000000 0.000000
    outer loop
      vertex 0.00000 40.88889 11.98831
      vertex 0.00000 38.33333 0.00000
      vertex 0.00000 38.33333 12.14415
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 38.33333 0.00000
      vertex 0.00000 40.88889 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 38.33333 12.14415
      vertex 0.00000 38.33333 0.00000
      vertex 0.00000 35.77778 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 0.000000
    outer loop
      vertex 0.00000 38.33333 12.14415
      vertex 0.00000 35.77778 0.00000
      vertex 0.00000 35.77778 11.82549
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 35.77778 0.00000
      vertex 0.00000 38.33333 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 35.77778 11.82549
      vertex 0.00000 35.77778 0.00000
      vertex 0.00000 33.22222 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 0.000000
    outer loop
      vertex 0.00000 35.77778 11.82549
      vertex 0.00000 33.22222 0.00000
      vertex 0.00000 33.22222 11.27394
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 33.22222 0.00000
      vertex 0.00000 35.77778 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 33.22222 11.27394
      vertex 0.00000 33.22222 0.00000
      vertex 0.00000 30.66667 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 0.000000
    outer loop
      vertex 0.00000 33.22222 11.27394
      vertex 0.00000 30.66667 0.00000
      vertex 0.00000 30.66667 10.78399
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 30.66667 0.00000
      vertex 0.00000 33.22222 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 30.66667 10.78399
      vertex 0.00000 30.66667 0.00000
      vertex 0.00000 28.11111 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 0.000000
    outer loop
      vertex 0.00000 30.66667 10.78399
      vertex 0.00000 28.11111 0.00000
      vertex 0.00000 28.11111 10.50778
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 28.11111 0.00000
      vertex 0.00000 30.66667 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 28.11111 10.50778
      vertex 0.00000 28.11111 0.00000
      vertex 0.00000 25.55556 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 0.000000
    outer loop
      vertex 0.00000 28.11111 10.50778
      vertex 0.00000 25.55556 0.00000
      vertex 0.00000 25.55556 10.37639
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 25.55556 0.00000
      vertex 0.00000 28.11111 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 25.55556 10.37639
      vertex 0.00000 25.55556 0.00000
      vertex 0.00000 23.00000 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 0.000000
    outer loop
      vertex 0.00000 25.55556 10.37639
      vertex 0.00000 23.00000 0.00000
      vertex 0.00000 23.00000 10.18806
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 23.00000 0.00000
      vertex 0.00000 25.55556 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 23.00000 10.18806
      vertex 0.00000 23.00000 0.00000
      vertex 0.00000 20.44444 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 0.000000
    outer loop
      vertex 0.00000 23.00000 10.18806
      vertex 0.00000 20.44444 0.00000
      vertex 0.00000 20.44444 9.77982
    endloop
  endfacet
  facet normal -0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 20.44444 0.00000
      vertex 0.00000 23.00000 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 20.44444 9.77982
      vertex 0.00000 20.44444 0.00000
      vertex 0.00000 17.88889 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 0.000000
    outer loop
      vertex 0.00000 20.44444 9.77982
      vertex 0.00000 17.88889 0.00000
      vertex 0.00000 17.88889 9.14706
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 17.88889 0.00000
      vertex 0.00000 20.44444 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 17.88889 9.14706
      vertex 0.00000 17.88889 0.00000
      vertex 0.00000 15.33333 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 0.000000
    outer loop
      vertex 0.00000 17.88889 9.14706
      vertex 0.00000 15.33333 0.00000
      vertex 0.00000 15.33333 8.44016
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 15.33333 0.00000
      vertex 0.00000 17.88889 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 15.33333 8.44016
      vertex 0.00000 15.33333 0.00000
      vertex 0.00000 12.77778 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 0.000000
    outer loop
      vertex 0.00000 15.33333 8.44016
      vertex 0.00000 12.77778 0.00000
      vertex 0.00000 12.77778 7.87343
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 12.77778 0.00000
      vertex 0.00000 15.33333 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 12.77778 7.87343
      vertex 0.00000 12.77778 0.00000
      vertex 0.00000 10.22222 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 0.000000
    outer loop
      vertex 0.00000 12.77778 7.87343
      vertex 0.00000 10.22222 0.00000
      vertex 0.00000 10.22222 7.63113
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 10.22222 0.00000
      vertex 0.00000 12.77778 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 10.22222 7.63113
      vertex 0.00000 10.22222 0.00000
      vertex 0.00000 7.66667 0.00000
    endloop
  endfacet
  facet normal -1.000000 -0.000000 0.000000
    outer loop
      vertex 0.00000 10.22222 7.63113
      vertex 0.00000 7.66667 0.00000
      vertex 0.00000 7.66667 7.82012
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 7.66667 0.00000
      vertex 0.00000 10.22222 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 7.66667 7.82012
      vertex 0.00000 7.66667 0.00000
      vertex 0.00000 5.11111 0.00000
    endloop
  endfacet
  facet normal -1.000000 -0.000000 0.000000
    outer loop
      vertex 0.00000 7.66667 7.82012
      vertex 0.00000 5.11111 0.00000
      vertex 0.00000 5.11111 8.45554
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 5.11111 0.00000
      vertex 0.00000 7.66667 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 5.11111 8.45554
      vertex 0.00000 5.11111 0.00000
      vertex 0.00000 2.55556 0.00000
    endloop
  endfacet
  facet normal -1.000000 -0.000000 0.000000
    outer loop
      vertex 0.00000 5.11111 8.45554
      vertex 0.00000 2.55556 0.00000
      vertex 0.00000 2.55556 9.44709
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 2.55556 0.00000
      vertex 0.00000 5.11111 0.00000
    endloop
  endfacet
  facet normal -1.000000 0.000000 -0.000000
    outer loop
      vertex 0.00000 2.55556 9.44709
      vertex 0.00000 2.55556 0.00000
      vertex 0.00000 0.00000 0.00000
    endloop
  endfacet
  facet normal -1.000000 -0.000000 0.000000
    outer loop
      vertex 0.00000 2.55556 9.44709
      vertex 0.00000 0.00000 0.00000
      vertex 0.00000 0.00000 10.58968
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex 48.00000 23.00000 0.00000
      vertex 0.00000 0.00000 0.00000
      vertex 0.00000 2.55556 0.00000
    endloop
  endfacet
endsolid signal_surface
```

</details>

## Research question

Can a GitHub README provide a coherent exploration of signal and noise through animated computational graphics, discrete interactive states, and spatial representation?

## Method

The base signal adds three harmonics. A seeded sum of 23 higher-frequency harmonics supplies the disturbance field. The mixed signal is the base plus 2.6 times the disturbance amplitude times that field. Transmission advances the phase over eight seconds. The five Decode states hold phase and sampling positions constant and vary just the amplitude. The archive plates sample the same disturbance and combine two phases of the base signal.

For the spatial extension, depth advances phase from 0 to 2π and raises the disturbance amplitude from 10% to 22%. Spatial samples average the disturbance over a narrow footprint to show the larger ridges. The wireframe projects the top vertices of the same triangulated surface that the STL closes with walls and a flat bottom. The embedded fence and the standalone STL carry identical geometry.

## Findings and limits

**Synthesis Verified with Renderer Limits.** In the initial automated Chrome validation on GitHub, the composition passed in both themes at 1440 × 900, 390 × 844, and 360 × 800. The archive stayed in one row on desktop and wrapped in reading order on mobile. Artwork selection followed the browser's color preference independently of the GitHub interface theme.

Transmission completed two eight-second cycles with continuity at each loop boundary. The static transmission SVG loaded from its raw URL. Its GitHub file page returned HTTP 503 during testing.

The acid Decode plate and the text link both scrolled to the visible Decode heading. All five disclosures worked independently with pointer, touch, and keyboard input. Multiple samples could be opened together and compared on the same amplitude scale.

The embedded STL rendered at 360 × 800 in the README file view and was inconsistent in other conditions. The standalone native viewer rendered in five of six viewport-and-theme combinations. Desktop rotation and the zoom, reset, and Wireframe controls worked in successful tests. Mobile drag was inconsistent, and pinch left the model unchanged. The tests recorded page and interaction timeouts alongside cases where the viewer appeared. The causes remain unverified. The static wireframe stayed available.

The README is about 327 kB and the standalone STL about 321 kB. The embedded fence repeats the standalone STL byte for byte, so the mesh accounts for most of the README payload. All assets reproduce deterministically. Creative review accepted the published composition.

**Project owner validation.** In a separate hands-on desktop Chrome session, 41 checks passed, with zero failures or partial results. Ten mobile checks were outside the session. All desktop categories passed, covering visual presentation, animation, navigation, Decode, both STL viewers, and environmental adaptation.

The owner verified desktop interaction directly, including mouse-drag rotation and scroll zoom for the embedded STL, native rotation and zoom controls, Solid, Surface Angle, and Wireframe modes, reset view, and the static Transmission link. The initial embedded load took an estimated 5–10 seconds. A subsequent refresh felt faster, and the cause of that difference remains unknown. Standalone STL load time was unmeasured.

The cross-theme test showed selective environmental adaptation. With GitHub's interface dark and the browser or system color preference set to light, SIGNAL, NOISE, the 02 / Noise archive plate, and the 03 / Interference archive plate displayed light variants. Transmission kept its dark background, and the Decode navigation plate stayed acid lime. The adaptive plates followed the browser preference, and the artwork remained readable in the tested combination.

Run `python generate.py` to rebuild the plates, mesh, and README from the [source template](README.source.md).

[Back to README Lab](../../README.md)
