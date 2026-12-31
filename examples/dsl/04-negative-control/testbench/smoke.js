test('deliberate wrong oracle', async (sim) => { sim.drive('a', 0); sim.drive('b', 0); sim.expect('q', 1); });
