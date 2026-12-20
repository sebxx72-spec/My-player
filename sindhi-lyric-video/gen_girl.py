"""AI se ek (ghair-haqeeqi) Sindhi larki ki tasveer banata hai, free SDXL-Turbo, CPU par.
Usage: python gen_girl.py out_dir [count]
"""
import sys, os, torch
from diffusers import AutoPipelineForText2Image

out = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
os.makedirs(out, exist_ok=True)
torch.set_num_threads(4)
pipe = AutoPipelineForText2Image.from_pretrained("stabilityai/sdxl-turbo", torch_dtype=torch.float32)
prompt = ("portrait photo of a beautiful young Sindhi Pakistani woman, shy pose, hand gently covering her mouth, "
          "looking away sideways, traditional Sindhi embroidered dress with mirror work, sheer pink dupatta over her head, "
          "braided hair, silver jhumka earrings, kohl eyes, soft warm studio light, plain dark background, "
          "photorealistic, sharp focus, 85mm, high detail skin")
for i in range(n):
    g = torch.Generator().manual_seed(1000 + i)
    img = pipe(prompt=prompt, num_inference_steps=4, guidance_scale=0.0, width=768, height=1024, generator=g).images[0]
    img.save(f"{out}/girl_{i}.png"); print("saved", i, flush=True)
