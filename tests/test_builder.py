from config_crafter.builder import craft_profile


def test_craft_profile_honors_theme():
    profile = craft_profile("trading", "low", notes="mock", seed=123)

    assert profile["theme"] == "trading"
    assert profile["risk"] == "low"
    stack = profile["stack"]
    assert set(stack.keys()) == {"runtime", "storage", "deployment", "observability"}
    assert isinstance(stack["runtime"], str)


def test_craft_profile_falls_back_to_web2():
    profile = craft_profile("unknown", "medium", seed=1)
    assert profile["theme"] == "unknown"
    assert profile["stack"]["deployment"]
