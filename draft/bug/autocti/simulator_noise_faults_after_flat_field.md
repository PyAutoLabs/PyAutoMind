# Three noise faults left in the CTI simulators

Type: bug
Target: autocti
Repos:
- PyAutoCTI
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a 1D simulation with `add_poisson_noise_to_data=True` differs from one without; a flat field with `read_noise=None` has no zero and no NaN in its noise map.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2027-01-01

Found while fixing the flat field simulator (PyAutoCTI#142, which does not change these):

- `SimulatorDataset1D(add_poisson_noise_to_data=True)` has no effect: `autocti/dataset_1d/dataset_1d/simulator.py` takes the argument and passes it on, and nothing in the 1D simulation reads it. Implement it or refuse it.
- `SimulatorImagingCI` in flat field mode with `read_noise=None`: the noise map is 0 outside the lit region, where the other modes use `noise_if_add_noise_false`.
- The same mode takes the square root of the noisy data, which can be negative for a very faint field, so the noise map has NaN. With a norm of 1 and a read noise of 0.5, 1137 of 10000 lit pixels are NaN (585 before #142, which adds the read noise squared as it should). From a norm of 30 there are none. Clip the data at zero inside the square root.

Source: cloud shift 2027-01-01-pm, PyAutoCTI#142 and its review.
