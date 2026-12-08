import { getMediaUrl } from "@/lib/formatters";
import { ImageOff } from "lucide-react";
import { useState } from "react";

interface IAdThumbnailProps {
    image: string;
}


export default function AdThumbnail({ image }: IAdThumbnailProps) {
    const [hasError, setHasError] = useState(false);

    if (!image || hasError)
        return (
            <div className="flex size-16 shrink-0 items-center justify-center rounded-xl bg-muted text-muted-foreground">
                <ImageOff aria-hidden="true" className="size-6"/>
            </div>
        )

    return (
        <img 
            src={getMediaUrl(image)} 
            alt=""
            loading="lazy"
            onError={() => setHasError(true)}
            className="size-16 shrink-0 rounded-xl border bg-muted object-cover"
        />
    )
}
