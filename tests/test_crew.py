from vyro.voice.crew import CrewProfile,CrewRouter
def test_named_crew_routing():
    r=CrewRouter(CrewProfile())
    assert r.route("Bruno, left?")==("spotter","left?")
    assert r.route("Gustavo, how is my pace?")==("engineer","how is my pace?")
