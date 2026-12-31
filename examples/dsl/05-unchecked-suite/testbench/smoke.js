test('checked', async (sim) => { sim.drive('a', 0); sim.drive('b', 0); sim.expect('q', 0); });
test('unchecked', async (sim) => { await sim.delay(1); });
