import type{ AdDetail, AdImage,  AdListItem } from "../types/ad";


const API_URL = (import.meta.env.VITE_API_URL || '/api').replace(/\/+$/,"")

async function request<T> (path:string, option?:RequestInit):Promise<T>{
    const response = await fetch(`${API_URL}${path}`,option);

    if(!response.ok){
        const data = await response.json().catch(()=>null)
        const message = data ?
            typeof data.detail === "string" ? data.detail : JSON.stringify(data) 
            : 
            `HTTP Error: ${response.status}`;

        throw new Error(message)
    }

    if(response.status === 204)
        return undefined as T;

    return (await response.json()) as T;
}

// Read all advertisements
export function listAds(signal?:AbortSignal){
    return request<AdListItem[]>("/ads",{signal});
}

// Read advertisement details
export function getAds(id:number,signal?:AbortSignal){
    return request<AdDetail>(`/ads/${id}`,{signal,})
}

// Create advertisement
export function createAd(data:FormData){
    return request<AdDetail>("/ads/",{
        method:"POST",
        body:data
    });
}

// Update advertisement
export function updateAd(id:number,data:FormData){
    return request<AdDetail>(`/ads/${id}`,{
        method:"PATCH",
        body:data
    })
}

// Delete advertisement
export function dalateAd(id:number){
    return request<void>(`/ads/${id}`,{method:"DELETE"});
}

// Upload gallery images
export function uploadGallery(id:number,files:File[]){
    const formData = new FormData();
    files.forEach(file=>formData.append("images",file))
    return request<AdImage[]>(
        `/ads/${id}/images/`,
        {method:"POST",body:formData}
    )
}

// Delete gallery image
export function deleteGalleryImage(adId:number,imageId:number){
    return request<void>(`/ads/${adId}/images/${imageId}`,{
        method:"DELETE"
    });
}

// Convert relative media paths to public URLs
export function imageUrl(path: string){
    const origin = new URL(API_URL,window.location.origin).origin;
    return new URL(path,origin).href;
}

// Format advertisement price
export function formatPrice(price:number){
    return `${new Intl.NumberFormat("fa-IR").format(price)} تومان`;
}

// Convert error to displayable message
export function errorMessage(error:unknown){
    return error instanceof Error   ?
        error.message   :
        "خطای غیرمنتظره‌ای رخ داده است.";
}