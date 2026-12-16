import subprocess


def test_example_plugin_simulation(tmp_path):
    result = subprocess.run(
        [
            "mocasin",
            "simulate",
            "graph=example",
            "trace=example",
            "mapper=random",
            "platform=odroid",
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert "Total simulated time:" in result.stdout
