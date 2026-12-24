# Food Browning Level Analysis

This project uses image processing techniques to estimate and classify the browning level of food products.

## Methodology

- Image loading and color conversion
- Food segmentation using GrabCut
- Brown color detection using HSV color space
- Dark and burned area detection
- Browning percentage calculation and classification
- Visualization of detected browned areas

## Browning Classification

- Lightly Browned: Below 30%
- Moderately Browned: 30% to below 60%
- Heavily Browned: 60% and above

## Test Results

| Sample | Browning Percentage | Classification |
|---|---|---|
| Light toast | 14.62% | Lightly Browned |
| Medium toast | 47.36% | Moderately Browned |
| Burned toast | 80.27% | Heavily Browned |

## Result Images

### Lightly Browned
![Light](light_result.png)

### Moderately Browned
![Moderate](browning_result.png)

### Heavily Browned
![Heavy](heavy_result.png)

## Technologies Used

- Python
- OpenCV
- NumPy
- Matplotlib

## How to Run

Install the required libraries:

    pip install -r requirements.txt

Run the program:

    python src/load_image.py

The program analyzes three sample images sequentially.

## Limitations

The segmentation region is manually defined for each sample image. Lighting, shadows and background objects may affect the results. Browning percentages are approximate and may vary slightly between runs.

## Future Improvements

- Automatic food region detection
- Improved segmentation accuracy
- Testing with different food products and lighting conditions
