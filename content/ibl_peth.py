"""Small JupyterLite-friendly implementation of the IBL PETH calculation."""

import numpy as np
from scipy.signal import convolve
from scipy.signal.windows import gaussian


def calculate_peths(
    spike_times,
    align_times,
    pre_time=0.2,
    post_time=0.5,
    bin_size=0.025,
    smoothing=0.025,
):
    """Return mean and standard deviation firing rate around alignment events.

    This follows the event binning, Gaussian smoothing, firing-rate conversion,
    and edge-padding approach used by ``brainbox.singlecell.calculate_peths``.
    It accepts one unit's spike times, so it does not need Brainbox's cluster
    containers or the rest of the ``ibllib`` package.
    """
    spike_times = np.asarray(spike_times, dtype=float)
    align_times = np.asarray(align_times, dtype=float)

    if align_times.size == 0:
        raise ValueError("At least one alignment event is required.")
    if not np.all(np.isfinite(align_times)):
        raise ValueError("Alignment times must all be finite.")
    if bin_size <= 0 or pre_time < 0 or post_time <= 0 or smoothing < 0:
        raise ValueError("Time parameters must be positive (pre_time may be zero).")
    if spike_times.size and np.any(np.diff(spike_times) < 0):
        spike_times = np.sort(spike_times)

    n_offset = 5 * int(np.ceil(smoothing / bin_size)) if smoothing > 0 else 0
    n_bins_pre = int(np.ceil(pre_time / bin_size)) + n_offset
    n_bins_post = int(np.ceil(post_time / bin_size)) + n_offset

    # These are bin edges, matching the IBL implementation. The extra bins at
    # each side keep smoothing from distorting the requested window boundaries.
    edges_rel = np.arange(-(n_bins_pre), n_bins_post + 1) * bin_size
    n_bins = edges_rel.size - 1
    binned = np.zeros((align_times.size, n_bins), dtype=float)

    if smoothing > 0:
        kernel_size = n_bins - 1 if n_bins % 2 == 0 else n_bins
        kernel = gaussian(kernel_size, std=smoothing / bin_size)
        kernel /= kernel.sum()

    for event_index, event_time in enumerate(align_times):
        edges = edges_rel + event_time
        start = np.searchsorted(spike_times, edges[0], side="left")
        stop = np.searchsorted(spike_times, edges[-1], side="right")
        event_spikes = spike_times[start:stop]
        counts = np.histogram(event_spikes, bins=edges)[0].astype(float)

        if smoothing > 0:
            counts = convolve(counts, kernel, mode="same")
        binned[event_index] = counts / bin_size

    tscale = (edges_rel[:-1] + edges_rel[1:]) / 2
    if n_offset:
        binned = binned[:, n_offset:-n_offset]
        tscale = tscale[n_offset:-n_offset]

    return binned.mean(axis=0), binned.std(axis=0), tscale
