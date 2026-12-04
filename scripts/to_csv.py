import glob
import numpy as np
import xarray as xr

f = glob.glob("data_full/*.nc")[0]
ds = xr.open_dataset(f).isel(depth=0)
ds = ds.assign_coords(
    row=("latitude", np.arange(ds.sizes["latitude"])),
    col=("longitude", np.arange(ds.sizes["longitude"])),
)
df = ds[["thetao", "so", "uo", "vo"]].to_dataframe().reset_index()
df = df.dropna(subset=["thetao", "so"])
df["time"] = df["time"].dt.strftime("%Y-%m")
df = df[["time", "row", "col", "latitude", "longitude", "thetao", "so", "uo", "vo"]].round(4)
df.to_csv("khanh_hoa_2020_2024.csv", index=False)
print("Số dòng:", len(df), "| Số tháng:", df["time"].nunique(), "| Số ô:", df[["row", "col"]].drop_duplicates().shape[0])
