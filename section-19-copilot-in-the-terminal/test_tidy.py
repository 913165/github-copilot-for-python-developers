from tidy import main


def make(folder, name, text):
    path = folder / name
    path.write_text(text)
    return path


def test_dry_run(tmp_path):
    photo = make(tmp_path, "photo.jpg", "photo")

    main([str(tmp_path)])

    assert photo.exists()
    assert not (tmp_path / "Pictures").exists()


def test_moves_jpg(tmp_path):
    photo = make(tmp_path, "photo.jpg", "photo")

    main([str(tmp_path), "--yes"])

    assert not photo.exists()
    assert (tmp_path / "Pictures" / "photo.jpg").read_text() == "photo"


def test_does_not_overwrite(tmp_path, capsys):
    photo = make(tmp_path, "photo.jpg", "new")
    pictures = tmp_path / "Pictures"
    pictures.mkdir()
    existing = make(pictures, "photo.jpg", "old")

    main([str(tmp_path), "--yes"])

    assert photo.read_text() == "new"
    assert existing.read_text() == "old"
    assert "skip" in capsys.readouterr().out.lower()


def test_undo(tmp_path):
    photo = make(tmp_path, "photo.jpg", "photo")

    main([str(tmp_path), "--yes"])
    main([str(tmp_path), "--undo"])

    assert photo.read_text() == "photo"
    assert not (tmp_path / "Pictures" / "photo.jpg").exists()
    assert not (tmp_path / "tidy_log.json").exists()
