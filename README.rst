PyOCTCalibration
================

Wavenumber calibration and dispersion compensation for optical coherence tomography.

Calibrate spectral-domain or swept-source optical coherence tomography using mirror
interferograms acquired on either side of zero delay. The workflow subtracts
backgrounds, linearizes the wavenumber axis, and estimates dispersion compensation.

.. figure:: https://raw.githubusercontent.com/MartinPdeS/OCT_calibration/HEAD/docs/images/calibration3.png

   Calibration diagnostic for wavenumber linearization and dispersion compensation.


Installation
------------

Run the processing scripts from the repository root. The calibration module imports CuPy and requires a compatible CUDA environment. Install the CuPy distribution matching your CUDA runtime alongside the analysis dependencies.

.. code-block:: console

   $ git clone https://github.com/MartinPdeS/OCT_calibration.git
   $ cd OCT_calibration
   $ python -m pip install -r requirements.txt matplotlib pandas

Calibrate a mirror acquisition
------------------------------

Run ``make test_calibration`` to exercise the bundled mirror data. See the `calibration guide <https://github.com/MartinPdeS/OCT_calibration/blob/HEAD/CALIBRATION.md>`__ for acquisition files, command-line options, and A-line, B-scan, and C-scan examples. The calibration method is described in `Attendu et al. (2019) <https://doi.org/10.1117/1.JBO.24.5.056001>`__.

License
-------

See the `PyOCTCalibration license <https://github.com/MartinPdeS/OCT_calibration/blob/HEAD/LICENSE>`__ for terms of use.
