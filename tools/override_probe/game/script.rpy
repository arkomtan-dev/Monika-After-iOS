# A tiny Ren'Py game for CI: checks that files in Documents/game win over
# the app's own (like replacing files in the game folder on PC), except
# Ren'Py's caches. MAS_IOS_DOCS_TEST points at docs/game here.
# Writes the result to probe_result.txt.

label main_menu:
    return

label start:
    python:
        import os

        def read(name):
            f = renpy.file(name)
            try:
                return f.read().decode("utf-8").strip()
            finally:
                f.close()

        cases = [
            ("replaced file", "mas_probe/override.txt", "documents"),
            ("file only in the app", "mas_probe/only_app.txt", "app"),
            ("cache file", "cache/mas_probe_cache.txt", "app"),
        ]
        out = [ ]
        ok = True
        for what, name, want in cases:
            got = read(name)
            out.append("{}: {} (want {})".format(what, got, want))
            ok = ok and got == want
        out.append("OK" if ok else "FAILED")

        with open(os.path.join(config.basedir, "probe_result.txt"), "w") as f:
            f.write("\n".join(out) + "\n")

        renpy.quit()
