export type AdImage = {
    id : number;
    image : string;
    created_at : string;
}

export type AdListItem = {
    id : number;
    title : string;
    price : number;
    featured_image : string;
    created_at : string;
}

export type AdDetail = AdListItem & {
    description : string;
    images : AdImage[];
    updated_at:string;
}