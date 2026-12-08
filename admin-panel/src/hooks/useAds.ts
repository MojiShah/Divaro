import { getAds } from "@/services/ads.service";
import type { AdListItem } from "@/types/ad";
import { useEffect, useState } from "react";

type AdsState = 
    | { status: "loading" }
    | { status: "success"; ads: AdListItem[] }
    | { status: "error"; message: string };

export default function useAds() {
    const [state,setState] = useState<AdsState>({ status: "loading" })
    const [requestId,setRequestId] = useState(0)

    useEffect(()=>{
        const controller = new AbortController()

        const loadAds = async() => {
            try{
                const data = await getAds(controller.signal)
                if(!controller.signal.aborted)
                    setState({ status: "success", ads: data });
            }catch(error){
                if(controller.signal.aborted)
                    return
                console.error("Fetch ads error:", error)
                setState({ status: "error", message: "دریافت آگهی‌ها با مشکل مواجه شد.", })
            }
        }

        loadAds()
        return () => {controller.abort()}
    },[requestId]);

    const refresh = () => {
        setState({status:"loading"});
        setRequestId(prev=>prev+1)
    };

    return {state,refresh}
}
