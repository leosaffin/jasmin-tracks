from jasmin_tracks import combine, datasets


for experiment in ["cx993", "cy021", "cy163"]:
    tracks = combine.get_tracks(
        "EERIE",
        drop=["hemisphere"],
        reduce_precision=True,
        filter_tcs=True,
        mask_value=1e25,
        fix_times=True,
        experiment=experiment,
    )

    details = (
        datasets["EERIE"].info[experiment].replace(",", "").replace(" ", "_").lower()
    )
    tracks.hrcn.save(f"EERIE_{details}_TCs.nc")
