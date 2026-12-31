test('xor truth cases', async (sim) => {
  sim.drive('a', 0);
  sim.drive('b', 0);
  await sim.delay(1);
  sim.expect('q', 0);
  sim.drive('b', 1);
  sim.expect('q', 1);
  sim.drive('a', 1);
  sim.expect('q', 0);
  sim.drive('b', 0);
  sim.expect('q', 1);
});
