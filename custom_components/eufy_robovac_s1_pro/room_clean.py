def build_timer(rooms: list[int], hour: int, minute: int,
                fan: int = 0, water: int = 0, mop: bool = False,
                repeats: int = 1, cycle: int = 0) -> bytes:
    """Baut eine TimerInfo nach dem Muster, das das Geraet selbst sendet.

    cycle = 0 erzeugt eine einmalige Aufgabe (Feld entfaellt), sonst eine
    Wochentagsmaske: Bit 0 = Sonntag ... Bit 6 = Samstag, 127 = taeglich.
    """
    params = _vf(1, 2)
    if fan:
        params += _lf(2, _vf(1, fan))
    if mop and water:
        params += _lf(3, _vf(1, water))
    if mop:
        params += _lf(4, _vf(1, 1))
    params += _lf(5, b"")
    for order, rid in enumerate(rooms):
        params += _lf(6, _vf(1, rid) + _vf(2, order))
    params += _vf(17, max(1, int(repeats)))

    timing = _vf(2, 1) + _vf(3, hour) + _vf(4, minute)
    desc = _vf(1, 1) + _lf(2, timing)
    if cycle:
        desc += _lf(3, _vf(1, cycle))

    return (
        _lf(1, _vf(1, 1))                    # id
        + _lf(2, _vf(1, 1) + _vf(2, 1))      # status: valid, opened
        + _lf(3, desc)                       # desc
        + _lf(4, _vf(1, 1))                  # addition
        + _lf(5, _vf(1, 1) + _lf(4, _lf(2, params)))   # action
    )
