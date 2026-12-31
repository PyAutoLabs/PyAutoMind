import resource; from setup import *; f = jax.jit(lp); z = jnp.asarray(np.array(json.load(open(f'best_{ARM}.json'))['z']))
def T(F):
    jax.block_until_ready(F(z)); t = []
    for _ in range(15): b = time.time(); jax.block_until_ready(F(z)); t.append(time.time() - b)
    return np.median(t)
print('TIME', ARM, 'dense' if os.environ.get('DENSE') else 'sparse', 'value %.3f gradient %.3f' % (T(f), T(g)), 'peak %.1f GB' % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6))
