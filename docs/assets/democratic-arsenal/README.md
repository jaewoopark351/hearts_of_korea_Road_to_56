# Democratic arsenal artwork sources

The compatibility port selected these two existing HOK images on 2026-12-05. They depict fictional Korean factory workers in 1936 and are AI-generated artwork, not archival photographs. HOK donor `C:/hoi/hearts_of_korea` was read-only, at HEAD `9346b3588ff1b08e1a57b1d392ce078ad6110933` with the selected artwork still uncommitted.

The [donor asset manifest](../../data/HOK_KOREAN_DEMOCRATIC_ARSENAL_ASSET_MANIFEST.json) is an exact source copy. Its prompts, original paths, authorship, export recipes and hashes describe the donor artwork. Its runtime UI, log and restoration results belong to the donor runs; they do not verify this RT56 port. The selected PNG originals are maintained provenance assets, not test screenshots.

| Role | Maintained selected original | Runtime copy | Sprite |
|---|---|---|---|
| Domestic declaration | [domestic_selected.png](generated/photos/domestic_selected.png) | [domestic.dds](../../../gfx/event_pictures/HOK_KOR/democratic_arsenal/domestic.dds), 209×176 RGBA | `GFX_HOK_KOR_democratic_arsenal_domestic` |
| World news | [news_selected.png](generated/photos/news_selected.png) | [news.dds](../../../gfx/event_pictures/HOK_KOR/democratic_arsenal/news.dds), 397×153 RGBA | `GFX_HOK_KOR_democratic_arsenal_news` |

Selection, DDS export and original HOK integration are credited to kpopmodder; generation used the built-in `image_gen` tool without reference images. The model name was not exposed. The compatibility port copies all four image files without cropping, recolouring, recompression or other edits and registers them through [its local GFX file](../../../interface/HOK_KOR_democratic_arsenal.gfx).

Before revising or reusing these images, read the [development artifact guide](../../HOK_DEVELOPMENT_ARTIFACT_ARCHIVE.md) and the donor manifest. Current import hashes and local static evidence are under `C:/hoi/test/hok-rt56-upstream-20261205-01/arsenal/`. Actual compatibility UI and gameplay verification must be recorded separately from the donor observations.
