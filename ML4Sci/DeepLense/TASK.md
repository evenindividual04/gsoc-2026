##  **Tests for Prospective GSoC 2026 Applicants**

Below are the tests we will use to evaluate prospective GSoC students for the [***DeepLense***](https://ml4sci.org/gsoc/projects/2026/project_DEEPLENSE.html) projects. After completing the first common test, please thoroughly complete the specific second test for your project of interest and (optionally) other second tests if you would like to also be considered for additional DeepLense projects at the same time (this may increase your chances of success, but make sure you don't do it at the expense of the specific project you are interested in)

**Note:** please work in your own github branch (i.e. NO PRs should be made). Send us a  
link to your code when you are finished and we will evaluate it.

* please use [this Google form](https://forms.gle/SPXo8kSwHHptcBmk9) to submit

**Please DO NOT contact mentors directly by email. Instead, please email ml4-sci@cern.ch with Project Title. The relevant mentors will then get in touch with you.**

**NOTE: YOU MUST ALSO SUBMIT A PROPOSAL THROUGH THE GOOGLE SUMMER OF CODE PORTAL TO BE CONSIDERED.** 

**Submission Guidelines**	

* You are required to submit Jupyter Notebooks for each task clearly showing your implementation.  
* Please also put your solution in a github repository and send us a link  
* You must calculate and present the required evaluation metrics for the validation data (90:10 train-test split).  
* When completed, please send your **CV**, a link to your **solution repository**, your **notebooks** and **trained model weights (if any)** to the following link:  
  * please use [this Google form](https://forms.gle/SPXo8kSwHHptcBmk9) to submit  
* **Submission deadline is April 1 or earlier (preferred)**

**Common Test I. Multi-Class Classification**

**Task:** Build a model for classifying the images into lenses using **PyTorch** or **Keras**. Pick the most appropriate approach and discuss your strategy.

**Dataset: [dataset.zip \- Google Drive](https://drive.google.com/file/d/1ZEyNMEO43u3qhJAwJeBZxFBEYc_pVYZQ/view)**

**Dataset Description:** The Dataset consists of three classes, strong lensing images with no substructure, subhalo substructure, and vortex substructure. The images have been normalized using min-max normalization, but you are free to use any normalization or data augmentation methods to improve your results.

**Evaluation Metrics:** ROC curve (Receiver Operating Characteristic curve) and AUC score (Area Under the ROC Curve) 

* Those interested in the [**Agentic AI**](https://ml4sci.org/gsoc/2026/proposal_DEEPLENSE1.html) Project should complete **Test II**  
* Those interested in the [**Quantum ML**](https://ml4sci.org/gsoc/2026/proposal_DEEPLENSE2.html) Project should complete **Test III**  
* Those interested in the [**Neural Operators**](https://ml4sci.org/gsoc/2026/proposal_DEEPLENSE3.html) Project should complete **Test IV**  
* Those interested in the [**Gravitational Lens Finding**](https://ml4sci.org/gsoc/2026/proposal_DEEPLENSE6.html) Project should complete **Test V**  
* Those interested in the [**Data Processing Pipeline**](https://ml4sci.org/gsoc/2026/proposal_DEEPLENSE7.html) Project should complete **Test V**   
* Those interested in the [**Super-resolution**](https://ml4sci.org/gsoc/2026/proposal_DEEPLENSE9.html) Project should complete **Test VI**  
* Those interested in the [**Physics-Guided ML**](https://ml4sci.org/gsoc/2026/proposal_DEEPLENSE5.html) Project should complete **Test VII**  
* Those interested in the [**Diffusion Models**](https://ml4sci.org/gsoc/2026/proposal_DEEPLENSE8.html) Project should complete **Tests VII and VIII**  
* Those interested in the [**Foundation Model**](https://ml4sci.org/gsoc/2026/proposal_DEEPLENSE4.html) Project should complete **Tests VII and IX**


**Specific Test II. Agentic AI**

**Task:** Build an agentic workflow using [Pydantic AI](https://ai.pydantic.dev/) or [Orchestral AI](https://github.com/orchestralAI/orchestral-ai) that wraps the DeepLenseSim simulation pipeline to generate strong gravitational lensing images through natural language interaction. Your agent should accept user prompts describing the desired simulation (e.g., substructure type, number of images, redshifts, resolution), orchestrate the appropriate calls to DeepLenseSim, and return generated images with structured metadata. Define Pydantic models for simulation parameters, implement tool functions the agent can invoke, and support at least two of the Model configurations (Model\_I through Model\_IV). The agent should include a human-in-the-loop component, asking follow-up questions to clarify or refine simulation parameters before execution. Pick the most appropriate approach and discuss your strategy.

**Repository:** [https://github.com/mwt5345/DeepLenseSim](https://github.com/mwt5345/DeepLenseSim)

**Evaluation Metrics:** Quality of agent architecture and tool design, correctness of generated simulations, structured output validation, and code modularity.

**Specific Test III. Quantum ML**

**Task:** Build a quantum machine learning model for classifying the images into lenses using a quantum computing framework such as Qiskit, PennyLane, or Cirq. Downsample and downscale the dataset to a size suitable for quantum circuits (e.g., reduce image resolution and/or apply dimensionality reduction techniques such as PCA). Design and train a parameterized quantum circuit (variational quantum classifier) for the multi-class classification task. Pick the most appropriate approach and discuss your strategy, including your choices for data encoding, circuit architecture, and classical-quantum hybrid training.

**Dataset: [dataset.zip \- Google Drive](https://drive.google.com/file/d/1ZEyNMEO43u3qhJAwJeBZxFBEYc_pVYZQ/view)**

**Dataset Description:** The Dataset consists of three classes, strong lensing images with no substructure, subhalo substructure, and vortex substructure. The images have been normalized using min-max normalization, but you are free to use any normalization or data augmentation methods to improve your results.

**Evaluation Metrics:** ROC curve (Receiver Operating Characteristic curve) and AUC score (Area Under the ROC Curve) 

**Specific Test IV. Neural Operators**

**Task:** Build a model for classifying the images into lenses using a neural operator architecture such as a Fourier Neural Operator (FNO) or DeepONet as the backbone, implemented in PyTorch or Keras. Your model should replace or augment the standard convolutional feature extractor with a neural operator layer that operates in function space (e.g., spectral convolutions via FFT for FNO). Compare the performance of your neural operator-based classifier against your Common Test I result. Pick the most appropriate approach and discuss your strategy, including your choice of operator architecture and how it differs from standard CNNs for this task.

**Dataset: [dataset.zip \- Google Drive](https://drive.google.com/file/d/1ZEyNMEO43u3qhJAwJeBZxFBEYc_pVYZQ/view)**

**Dataset Description:** The Dataset consists of three classes, strong lensing images with no substructure, subhalo substructure, and vortex substructure. The images have been normalized using min-max normalization, but you are free to use any normalization or data augmentation methods to improve your results.

**Evaluation Metrics:** ROC curve (Receiver Operating Characteristic curve) and AUC score (Area Under the ROC Curve) 

**Specific Test V. Lens Finding & Data Pipelines**

**Task:** Build a model identifying lenses using **PyTorch** or **Keras**. For the training use the images in `train_lenses` and `train_nonlenses` directories, for evaluation use the images from test\_lenses and test\_nonlenses directories. Note that the number of non-lenses is much larger than the number of lensed galaxies. Pick the most appropriate approach and discuss your strategy.

**Dataset:**

[https://drive.google.com/file/d/1doUhVoq1-c9pamZVLpvjW1YRDMkKO1Q5/view?usp=drive\_link](https://drive.google.com/file/d/1doUhVoq1-c9pamZVLpvjW1YRDMkKO1Q5/view?usp=drive_link)

**Dataset Description:** A dataset comprising observational data of strong lenses and non-lensed galaxies. Images in [three different filters](https://skyserver.sdss.org/dr1/en/proj/advanced/color/sdssfilters.asp) are available for each object, so the shape of each object array is (3, 64, 64). Lensed objects are placed in the directory `train_lenses` and `test_lenses`, non-lensed galaxies are in `train_nonlenses` and `test_nonlenses`.

**Evaluation Metrics:** ROC curve (Receiver Operating Characteristic curve) and AUC score (Area Under the ROC Curve) 

**Specific Test VI. Image Super-resolution** 

**Task VI.A:** Train a deep learning-based super resolution algorithm of your choice to upscale low-resolution strong lensing images using the provided high-resolution samples as ground truths. Please implement your approach in **PyTorch** or **Keras** and discuss your strategy.

**Dataset:** [https://drive.google.com/file/d/1uJmDZw649XS-r-dYs9WD-OPwF\_TIroVw/view?usp=sharing](https://drive.google.com/file/d/1uJmDZw649XS-r-dYs9WD-OPwF_TIroVw/view?usp=sharing)

**Dataset Description:** The dataset comprises simulated strong lensing images with no substructure at multiple resolutions: high-resolution (HR) and low-resolution (LR).

**Evaluation Metrics:** MSE (Mean Squared Error), SSIM (Structural Similarity Index), PSNR (Peak Signal-to-Noise Ratio)

**Task VI.B:** Train a deep learning-based super-resolution algorithm of your choice to enhance low-resolution strong lensing images using a limited dataset of real HR/LR pairs collected from HSC and HST telescopes. You can adapt and fine-tune your super-resolution model from Task III.A. or use any other approach, such as few-shot learning strategies, transfer learning, domain adaptation, or data augmentation techniques, etc. Please implement your approach in **PyTorch** or **Keras** and discuss your strategy.

**Dataset:** [https://drive.google.com/file/d/1plYfM-jFJT7TbTMVssuCCFvLzGdxMQ4h/view?usp=sharing](https://drive.google.com/file/d/1plYfM-jFJT7TbTMVssuCCFvLzGdxMQ4h/view?usp=sharing)

**Dataset Description:** The dataset comprises 300 strong lensing image pairs at multiple resolutions: high-resolution (HR) and low-resolution (LR).

**Evaluation Metrics:** MSE (Mean Squared Error), SSIM (Structural Similarity Index), PSNR (Peak Signal-to-Noise Ratio)

**Specific Test VII. Physics-Guided ML**

**Task:** Build a model for classifying the images into lenses using **PyTorch** or **Keras**. Your architecture should take the form of a physics informed neural network ([PINN](https://medium.com/@lucas.jose.veloso.de.souza/lensiformer-a-relativistic-physics-informed-vision-transformer-architecture-for-dark-matter-a119f6d0dc0d)). In this case, use the gravitational lensing equation in your architecture to improve network performance over your Common Test result. 

**Dataset: [dataset.zip \- Google Drive](https://drive.google.com/file/d/1ZEyNMEO43u3qhJAwJeBZxFBEYc_pVYZQ/view)**

**Dataset Description:** The Dataset consists of three classes, strong lensing images with no substructure, subhalo substructure, and vortex substructure. The images have been normalized using min-max normalization, but you are free to use any normalization or data augmentation methods to improve your results.

**Evaluation Metrics:** ROC curve (Receiver Operating Characteristic curve) and AUC score (Area Under the ROC Curve) 

**Specific Test VIII. Diffusion Models** 

**Task:** Develop a generative model to simulate realistic strong gravitational lensing images. Train a diffusion model ([DDPM](https://arxiv.org/abs/2006.11239)) to generate lensing images. You are encouraged to explore various architectures and implementations within the diffusion model framework. Please implement your approach in **PyTorch** or **Keras** and discuss your strategy.

**Dataset:** [https://drive.google.com/file/d/1cJyPQzVOzsCZQctNBuHCqxHnOY7v7UiA/view?usp=sharing](https://drive.google.com/file/d/1cJyPQzVOzsCZQctNBuHCqxHnOY7v7UiA/view?usp=sharing)

**Dataset Description:** The dataset comprises 10,000 strong lensing images to train your model.

**Evaluation Metrics:** Use qualitative assessments and quantitative metrics such as Fréchet Inception Distance (FID) to measure the realism and variety of the generated samples.

**Specific Test IX. Foundation Model** 

**Task IX.A:** Train a [Masked Autoencoder (MAE)](https://arxiv.org/abs/2111.06377) on the no\_sub samples from the provided dataset to learn a feature representation of strong lensing images. The MAE should be trained for reconstructing masked portions of input images. Once this pre-training phase is complete, fine-tune the model on the full dataset for a multi-class classification task to distinguish between the three classes. Please implement your approach in **PyTorch** or **Keras** and discuss your strategy.

**Dataset:** [https://drive.google.com/file/d/1znqUeFzYz-DeAE3dYXD17qoMPK82Whji/view?usp=sharing](https://drive.google.com/file/d/1znqUeFzYz-DeAE3dYXD17qoMPK82Whji/view?usp=sharing)

**Dataset Description:** The Dataset consists of three classes: no\_sub (no substructure), cdm (cold dark matter substructure), and axion (axion-like particle substructure).

**Evaluation Metrics:** ROC curve (Receiver Operating Characteristic curve) and AUC score (Area Under the ROC Curve) 

**Task IX.B:** Take the pre-trained model from Task VI.A and fine-tune it for a super-resolution task. The model should be fine-tuned to upscale low-resolution strong lensing images using the provided high-resolution samples as ground truths. Please implement your approach in **PyTorch** or **Keras** and discuss your strategy.

**Dataset:** [https://drive.google.com/file/d/1uJmDZw649XS-r-dYs9WD-OPwF\_TIroVw/view?usp=sharing](https://drive.google.com/file/d/1uJmDZw649XS-r-dYs9WD-OPwF_TIroVw/view?usp=sharing)

**Dataset Description:** The dataset comprises simulated strong lensing images with no substructure at multiple resolutions: high-resolution (HR) and low-resolution (LR).

**Evaluation Metrics:** MSE (Mean Squared Error), SSIM (Structural Similarity Index), PSNR (Peak Signal-to-Noise Ratio)

**Submission Guidelines**	

* You are required to submit Jupyter Notebooks for each task clearly showing your implementation.  
* Please also put your solution in a github repository and send us a link  
* You must calculate and present the required evaluation metrics for the validation data (90:10 train-test split).  
* When completed, please send your **CV**, a link to your **solution repository**, your **notebooks** and **trained model weights (if any)** to the following link:  
  * please use [this Google form](https://forms.gle/SPXo8kSwHHptcBmk9) to submit  
* **Submission deadline is April 1**

