from jasmin_tracks import combine, datasets


kws = dict(
    dataset="EERIE",
    drop=["hemisphere"],
    reduce_precision=True,
    mask_value=1e25,
)

for experiment in ["cx993", "cy021", "cy163"]:
    details = (
        datasets["EERIE"]
        .info["experiment"][experiment]
        .replace(",", "")
        .replace(" ", "_")
        .lower()
    )

    tracks = combine.get_tracks(
        **kws,
        filter_tcs=True,
        filter_tcs_per_file=True,
        fix_times=True,
        experiment=experiment,
    )
    tracks.hrcn.save(f"EERIE_{details}_TCs.nc")

    tracks = combine.get_tracks(
        **kws,
        alternative="tcident",
        experiment=experiment,
    )
    tracks.hrcn.save(f"EERIE_{details}_tcident.nc")
