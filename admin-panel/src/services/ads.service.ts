import type { AdListItem } from "@/types/ad";

const API_URL = (
  import.meta.env.VITE_API_URL || "/api"
).replace(/\/+$/, "");

export async function getAds(signal?: AbortSignal): Promise<AdListItem[]>{
    const response = await fetch(`${API_URL}/ads/`,{signal});
    if(!response.ok)
        throw new Error(`HTTP Error: ${response.status}`);
    
    return response.json()
}
