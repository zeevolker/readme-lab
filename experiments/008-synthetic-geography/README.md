# EXP-008 — Synthetic Geography

Can synthetic geospatial data become a visual medium in GitHub's native map renderer?

## Specimen

**Sable Reach** is a fictional archipelago placed in open water near Point Nemo in the South Pacific. The islands, route, and observation sites are synthetic geometry. They do not represent real land, measurements, or navigational data. [Point Nemo reference](https://oceanservice.noaa.gov/facts/nemo.html)

**B — Native file viewer.** [Open the standalone GeoJSON](archipelago.geojson).

**A — Embedded map.** The same data appears in the Markdown block below.

```geojson
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "id": "vela",
      "properties": {
        "title": "Vela",
        "description": "Fictional island with a seeded coastline.",
        "synthetic": true,
        "fill": "#1aa891",
        "stroke": "#13776c",
        "fill-opacity": 0.4,
        "stroke-width": 2
      },
      "geometry": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              -123.722664,
              -48.790343
            ],
            [
              -123.730679,
              -48.782945
            ],
            [
              -123.748964,
              -48.779642
            ],
            [
              -123.772101,
              -48.780249
            ],
            [
              -123.789751,
              -48.780182
            ],
            [
              -123.799197,
              -48.7752
            ],
            [
              -123.807663,
              -48.766633
            ],
            [
              -123.822328,
              -48.759773
            ],
            [
              -123.843182,
              -48.757841
            ],
            [
              -123.866538,
              -48.759919
            ],
            [
              -123.890074,
              -48.764495
            ],
            [
              -123.911527,
              -48.771939
            ],
            [
              -123.927225,
              -48.782318
            ],
            [
              -123.936647,
              -48.793274
            ],
            [
              -123.945563,
              -48.802315
            ],
            [
              -123.959272,
              -48.809896
            ],
            [
              -123.973999,
              -48.818091
            ],
            [
              -123.980676,
              -48.827083
            ],
            [
              -123.977586,
              -48.835284
            ],
            [
              -123.97351,
              -48.842638
            ],
            [
              -123.976097,
              -48.851185
            ],
            [
              -123.98202,
              -48.861726
            ],
            [
              -123.982285,
              -48.872155
            ],
            [
              -123.973358,
              -48.880183
            ],
            [
              -123.958217,
              -48.885719
            ],
            [
              -123.939153,
              -48.888938
            ],
            [
              -123.915904,
              -48.887992
            ],
            [
              -123.890695,
              -48.881425
            ],
            [
              -123.868789,
              -48.872121
            ],
            [
              -123.851708,
              -48.865738
            ],
            [
              -123.834567,
              -48.864501
            ],
            [
              -123.813261,
              -48.864784
            ],
            [
              -123.79059,
              -48.861848
            ],
            [
              -123.771605,
              -48.854957
            ],
            [
              -123.756123,
              -48.846429
            ],
            [
              -123.740819,
              -48.837589
            ],
            [
              -123.72679,
              -48.828036
            ],
            [
              -123.719079,
              -48.817903
            ],
            [
              -123.718574,
              -48.808237
            ],
            [
              -123.720432,
              -48.799205
            ],
            [
              -123.722664,
              -48.790343
            ]
          ]
        ]
      }
    },
    {
      "type": "Feature",
      "id": "aster",
      "properties": {
        "title": "Aster",
        "description": "Fictional island with a seeded coastline.",
        "synthetic": true,
        "fill": "#1aa891",
        "stroke": "#13776c",
        "fill-opacity": 0.4,
        "stroke-width": 2
      },
      "geometry": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              -123.523386,
              -48.676796
            ],
            [
              -123.53445,
              -48.669297
            ],
            [
              -123.540886,
              -48.662888
            ],
            [
              -123.543077,
              -48.656264
            ],
            [
              -123.547579,
              -48.649656
            ],
            [
              -123.557582,
              -48.644453
            ],
            [
              -123.569885,
              -48.640648
            ],
            [
              -123.58098,
              -48.636622
            ],
            [
              -123.591654,
              -48.631758
            ],
            [
              -123.604165,
              -48.627395
            ],
            [
              -123.618576,
              -48.62446
            ],
            [
              -123.634215,
              -48.621968
            ],
            [
              -123.651674,
              -48.619348
            ],
            [
              -123.670074,
              -48.618847
            ],
            [
              -123.68453,
              -48.623414
            ],
            [
              -123.690574,
              -48.632518
            ],
            [
              -123.690626,
              -48.642086
            ],
            [
              -123.692195,
              -48.648928
            ],
            [
              -123.699095,
              -48.653589
            ],
            [
              -123.707956,
              -48.658351
            ],
            [
              -123.71436,
              -48.664194
            ],
            [
              -123.718436,
              -48.670829
            ],
            [
              -123.72171,
              -48.6782
            ],
            [
              -123.721863,
              -48.686168
            ],
            [
              -123.71507,
              -48.693487
            ],
            [
              -123.7023,
              -48.69898
            ],
            [
              -123.688828,
              -48.703505
            ],
            [
              -123.677198,
              -48.708828
            ],
            [
              -123.664671,
              -48.714301
            ],
            [
              -123.648878,
              -48.716669
            ],
            [
              -123.632262,
              -48.714175
            ],
            [
              -123.618439,
              -48.709331
            ],
            [
              -123.606923,
              -48.70615
            ],
            [
              -123.594549,
              -48.705676
            ],
            [
              -123.580274,
              -48.705835
            ],
            [
              -123.565213,
              -48.704867
            ],
            [
              -123.549374,
              -48.702778
            ],
            [
              -123.532689,
              -48.699479
            ],
            [
              -123.519271,
              -48.693841
            ],
            [
              -123.515802,
              -48.685638
            ],
            [
              -123.523386,
              -48.676796
            ]
          ]
        ]
      }
    },
    {
      "type": "Feature",
      "id": "lumen",
      "properties": {
        "title": "Lumen",
        "description": "Fictional island with a seeded coastline.",
        "synthetic": true,
        "fill": "#1aa891",
        "stroke": "#13776c",
        "fill-opacity": 0.4,
        "stroke-width": 2
      },
      "geometry": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              -123.286459,
              -48.714637
            ],
            [
              -123.289705,
              -48.703209
            ],
            [
              -123.297632,
              -48.692813
            ],
            [
              -123.309354,
              -48.683222
            ],
            [
              -123.323898,
              -48.673364
            ],
            [
              -123.344262,
              -48.66641
            ],
            [
              -123.371593,
              -48.668692
            ],
            [
              -123.400022,
              -48.681774
            ],
            [
              -123.422704,
              -48.698837
            ],
            [
              -123.440454,
              -48.711578
            ],
            [
              -123.4592,
              -48.71868
            ],
            [
              -123.480539,
              -48.72492
            ],
            [
              -123.500583,
              -48.733847
            ],
            [
              -123.517701,
              -48.744885
            ],
            [
              -123.534762,
              -48.756818
            ],
            [
              -123.551835,
              -48.770013
            ],
            [
              -123.562971,
              -48.784263
            ],
            [
              -123.564498,
              -48.797823
            ],
            [
              -123.561649,
              -48.810286
            ],
            [
              -123.561012,
              -48.823526
            ],
            [
              -123.559238,
              -48.837372
            ],
            [
              -123.546275,
              -48.846845
            ],
            [
              -123.519736,
              -48.84728
            ],
            [
              -123.489466,
              -48.841216
            ],
            [
              -123.465886,
              -48.83656
            ],
            [
              -123.449173,
              -48.837768
            ],
            [
              -123.432855,
              -48.842062
            ],
            [
              -123.413075,
              -48.844884
            ],
            [
              -123.389852,
              -48.845264
            ],
            [
              -123.363272,
              -48.843725
            ],
            [
              -123.334788,
              -48.838282
            ],
            [
              -123.310607,
              -48.826466
            ],
            [
              -123.296939,
              -48.810052
            ],
            [
              -123.291128,
              -48.793971
            ],
            [
              -123.283622,
              -48.780506
            ],
            [
              -123.270979,
              -48.767796
            ],
            [
              -123.261388,
              -48.754501
            ],
            [
              -123.263449,
              -48.742483
            ],
            [
              -123.27408,
              -48.733276
            ],
            [
              -123.283029,
              -48.724879
            ],
            [
              -123.286459,
              -48.714637
            ]
          ]
        ]
      }
    },
    {
      "type": "Feature",
      "id": "tern",
      "properties": {
        "title": "Tern",
        "description": "Fictional island with a seeded coastline.",
        "synthetic": true,
        "fill": "#1aa891",
        "stroke": "#13776c",
        "fill-opacity": 0.4,
        "stroke-width": 2
      },
      "geometry": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              -122.934348,
              -48.794814
            ],
            [
              -122.938496,
              -48.783636
            ],
            [
              -122.945468,
              -48.772833
            ],
            [
              -122.955517,
              -48.762472
            ],
            [
              -122.968326,
              -48.752883
            ],
            [
              -122.978331,
              -48.744627
            ],
            [
              -122.980704,
              -48.736437
            ],
            [
              -122.979617,
              -48.726066
            ],
            [
              -122.984935,
              -48.713841
            ],
            [
              -123.000866,
              -48.70306
            ],
            [
              -123.022499,
              -48.695768
            ],
            [
              -123.043809,
              -48.690242
            ],
            [
              -123.064085,
              -48.684265
            ],
            [
              -123.084644,
              -48.678985
            ],
            [
              -123.104022,
              -48.677183
            ],
            [
              -123.120133,
              -48.678893
            ],
            [
              -123.133929,
              -48.681576
            ],
            [
              -123.146674,
              -48.68435
            ],
            [
              -123.155954,
              -48.689033
            ],
            [
              -123.159564,
              -48.696169
            ],
            [
              -123.162321,
              -48.702889
            ],
            [
              -123.172787,
              -48.706695
            ],
            [
              -123.191389,
              -48.709512
            ],
            [
              -123.206817,
              -48.715524
            ],
            [
              -123.207596,
              -48.725896
            ],
            [
              -123.19389,
              -48.737936
            ],
            [
              -123.174496,
              -48.748965
            ],
            [
              -123.155435,
              -48.758514
            ],
            [
              -123.1365,
              -48.766651
            ],
            [
              -123.117147,
              -48.772947
            ],
            [
              -123.099373,
              -48.778232
            ],
            [
              -123.083582,
              -48.784899
            ],
            [
              -123.066809,
              -48.793475
            ],
            [
              -123.04769,
              -48.800619
            ],
            [
              -123.029198,
              -48.803004
            ],
            [
              -123.01329,
              -48.802204
            ],
            [
              -122.996383,
              -48.802913
            ],
            [
              -122.974707,
              -48.806348
            ],
            [
              -122.952128,
              -48.808238
            ],
            [
              -122.937466,
              -48.80422
            ],
            [
              -122.934348,
              -48.794814
            ]
          ]
        ]
      }
    },
    {
      "type": "Feature",
      "id": "sable",
      "properties": {
        "title": "Sable",
        "description": "Fictional island with a seeded coastline.",
        "synthetic": true,
        "fill": "#1aa891",
        "stroke": "#13776c",
        "fill-opacity": 0.4,
        "stroke-width": 2
      },
      "geometry": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              -122.811765,
              -48.887615
            ],
            [
              -122.814394,
              -48.881151
            ],
            [
              -122.816059,
              -48.873612
            ],
            [
              -122.823049,
              -48.867594
            ],
            [
              -122.838108,
              -48.866285
            ],
            [
              -122.856742,
              -48.869409
            ],
            [
              -122.873106,
              -48.873424
            ],
            [
              -122.886078,
              -48.8757
            ],
            [
              -122.897901,
              -48.876693
            ],
            [
              -122.910096,
              -48.877701
            ],
            [
              -122.923467,
              -48.878612
            ],
            [
              -122.939537,
              -48.879213
            ],
            [
              -122.958098,
              -48.881133
            ],
            [
              -122.974433,
              -48.886401
            ],
            [
              -122.983123,
              -48.894576
            ],
            [
              -122.984942,
              -48.903117
            ],
            [
              -122.986308,
              -48.91054
            ],
            [
              -122.990725,
              -48.917502
            ],
            [
              -122.99426,
              -48.924576
            ],
            [
              -122.991627,
              -48.930816
            ],
            [
              -122.983688,
              -48.93542
            ],
            [
              -122.975584,
              -48.939268
            ],
            [
              -122.969425,
              -48.943498
            ],
            [
              -122.962892,
              -48.947698
            ],
            [
              -122.954401,
              -48.951091
            ],
            [
              -122.945269,
              -48.954611
            ],
            [
              -122.935848,
              -48.959631
            ],
            [
              -122.923544,
              -48.964662
            ],
            [
              -122.907105,
              -48.965602
            ],
            [
              -122.890033,
              -48.96029
            ],
            [
              -122.876739,
              -48.9513
            ],
            [
              -122.867077,
              -48.943011
            ],
            [
              -122.857717,
              -48.937058
            ],
            [
              -122.847607,
              -48.932032
            ],
            [
              -122.838457,
              -48.926567
            ],
            [
              -122.830333,
              -48.920712
            ],
            [
              -122.821092,
              -48.914557
            ],
            [
              -122.811299,
              -48.90763
            ],
            [
              -122.805697,
              -48.900199
            ],
            [
              -122.807101,
              -48.89347
            ],
            [
              -122.811765,
              -48.887615
            ]
          ]
        ]
      }
    },
    {
      "type": "Feature",
      "id": "transect",
      "properties": {
        "title": "Southern transect",
        "description": "Fictional exploration route passing south of the islands.",
        "synthetic": true,
        "stroke": "#bf6429",
        "stroke-width": 3,
        "stroke-opacity": 0.85
      },
      "geometry": {
        "type": "LineString",
        "coordinates": [
          [
            -124.07627,
            -49.002431
          ],
          [
            -124.055624,
            -48.993364
          ],
          [
            -124.0272,
            -48.979806
          ],
          [
            -123.993464,
            -48.964252
          ],
          [
            -123.956883,
            -48.949197
          ],
          [
            -123.919922,
            -48.937137
          ],
          [
            -123.885048,
            -48.930566
          ],
          [
            -123.851533,
            -48.931356
          ],
          [
            -123.81726,
            -48.937885
          ],
          [
            -123.782607,
            -48.947409
          ],
          [
            -123.747954,
            -48.957182
          ],
          [
            -123.713681,
            -48.96446
          ],
          [
            -123.680167,
            -48.966498
          ],
          [
            -123.647664,
            -48.96157
          ],
          [
            -123.61592,
            -48.951526
          ],
          [
            -123.584555,
            -48.938987
          ],
          [
            -123.553191,
            -48.926573
          ],
          [
            -123.521447,
            -48.916904
          ],
          [
            -123.488944,
            -48.912599
          ],
          [
            -123.45543,
            -48.915199
          ],
          [
            -123.421156,
            -48.922913
          ],
          [
            -123.386504,
            -48.933373
          ],
          [
            -123.351851,
            -48.944207
          ],
          [
            -123.317578,
            -48.953044
          ],
          [
            -123.284063,
            -48.957515
          ],
          [
            -123.25077,
            -48.955831
          ],
          [
            -123.217287,
            -48.94953
          ],
          [
            -123.184183,
            -48.941233
          ],
          [
            -123.152029,
            -48.93356
          ],
          [
            -123.121391,
            -48.929131
          ],
          [
            -123.092841,
            -48.930566
          ],
          [
            -123.068021,
            -48.940235
          ],
          [
            -123.046806,
            -48.956517
          ],
          [
            -123.027108,
            -48.976043
          ],
          [
            -123.006841,
            -48.995444
          ],
          [
            -122.983918,
            -49.011351
          ],
          [
            -122.956253,
            -49.020397
          ],
          [
            -122.920399,
            -49.02127
          ],
          [
            -122.877336,
            -49.016404
          ],
          [
            -122.831617,
            -49.008045
          ],
          [
            -122.787795,
            -48.998438
          ],
          [
            -122.750423,
            -48.989829
          ],
          [
            -122.724054,
            -48.984464
          ]
        ]
      }
    },
    {
      "type": "Feature",
      "id": "station-1",
      "properties": {
        "title": "West approach",
        "description": "Fictional offshore observation station 1.",
        "synthetic": true,
        "marker-color": "#7c3db5",
        "marker-size": "medium"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -123.885048,
          -48.930566
        ]
      }
    },
    {
      "type": "Feature",
      "id": "station-2",
      "properties": {
        "title": "Central passage",
        "description": "Fictional offshore observation station 2.",
        "synthetic": true,
        "marker-color": "#7c3db5",
        "marker-size": "medium"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -123.488944,
          -48.912599
        ]
      }
    },
    {
      "type": "Feature",
      "id": "station-3",
      "properties": {
        "title": "South reach",
        "description": "Fictional offshore observation station 3.",
        "synthetic": true,
        "marker-color": "#7c3db5",
        "marker-size": "medium"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -122.956253,
          -49.020397
        ]
      }
    }
  ]
}
```

## Method

A seeded set of harmonics perturbs five elliptical coastlines. A smooth transect passes south of the islands and carries three offshore stations. Polygons, a LineString, and Points give the study three spatial layers. Each feature carries a title, a description, and a synthetic flag. Color and stroke properties serve as compatibility probes.

## Findings

**Verified with Limitations.** The embedded map and standalone viewer both rendered on GitHub in successful runs. Desktop drag and wheel zoom changed the embedded map. The viewer displayed the five islands, the route, and the observation points. It clustered nearby markers at narrower widths.

In a later manual check, only West approach opened a popup. Central passage and South reach did not open popups in that check, for a partial result of one in three. The West approach popup showed the `marker-color` value `#7c3db5` while the marker remained blue. The cause of the other two outcomes remains unverified.

[GeoJSON in Markdown](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams#creating-geojson-and-topojson-maps) · [Native map viewer](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files#mapping-geojson-and-topojson-files)

## Limits

The successful renders used the viewer's blue palette. The custom colors did not appear, and line width and opacity were not verified. Automated clicks on the tested polygon and route did not open popups.

At 390 px, dragging panned the standalone map while pinch zoomed the browser page. Interaction at 360 px remains unverified. Some visits returned HTTP 200 and then showed source or a viewer error. The cause of those rendering failures remains unverified.

[GitHub's map renderer announcement](https://github.blog/changelog/2022-06-28-transitioning-from-mapbox-to-azure-maps/)

## Source

Run `python generate.py` in this directory to rebuild the GeoJSON and its matching README block. The [generator](generate.py) uses only the Python standard library.

[Back to README Lab](../../README.md)
