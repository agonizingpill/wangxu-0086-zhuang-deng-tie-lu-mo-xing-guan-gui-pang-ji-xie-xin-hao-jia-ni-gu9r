"""Two model track signals and reproducible simulated lighting evidence."""


def seed(conn):
    with conn.cursor() as cur:
        cur.executemany("INSERT INTO track_displays VALUES(%s,%s,%s,%s,%s) ON CONFLICT DO NOTHING",[
            ("DISPLAY-X","Rainy platform demonstration","TRACK-XS","LAMP-H17","green_disc"),
            ("DISPLAY-Y","Freight hall demonstration","TRACK-YV","LAMP-H31","amber_bar"),
        ])
        examples=[]
        for i in range(54):
            contrast=.14+((i*11)%37)*.02
            ratio=.16+((i*13)%33)*.021
            scatter=.04+((i*17)%22)*.033
            clear=(contrast+.68*ratio-.61*scatter>.48) and (contrast>.25)
            examples.append((f"TRA-{i:03}",contrast,ratio,scatter,clear))
        cur.executemany("INSERT INTO reference_visibility VALUES(%s,%s,%s,%s,%s) ON CONFLICT DO NOTHING",examples)
