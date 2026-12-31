test('seeded bits', async (sim) => {
  const cg = sim.covergroup('values', {
    coverpoint: () => sim.read('q'),
    bins: { zero: [0], one: [1] }
  });
  for (let i = 0; i < 8; i++) {
    const value = rand(0, 1);
    sim.drive('a', value);
    await sim.delay(1);
    sim.expect('q', value, 'mirror');
    cg.sample();
  }
});
