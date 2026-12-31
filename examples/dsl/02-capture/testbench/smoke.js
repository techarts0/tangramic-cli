sim.setTimeScale('ns', 'ns');
sim.setBackgroundClock('clk', 4);
test('reset and capture', async (sim) => {
  sim.drive('rst', 1);
  sim.drive('d', 1);
  await sim.posedge('clk');
  sim.expect('q', 0, 'reset');
  sim.drive('rst', 0);
  await sim.posedge('clk');
  sim.expect('q', 1, 'capture high');
  sim.drive('d', 0);
  await sim.posedge('clk');
  sim.expect('q', 0, 'capture low');
});
