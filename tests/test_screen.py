from tools.screenshots import run


def test_a_whole_fight_can_be_played_with_the_mouse_and_keys():
    assert run(shots=False) in ("ambush", "squad down", "mast down")
