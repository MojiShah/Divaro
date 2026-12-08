import { Inbox } from "lucide-react";

interface IEmptyStateProps{
  title: string;
  description: string;
};

export function EmptyState({title,description}:IEmptyStateProps){
    return(
        <div className="flex flex-col items-center justify-center gap-4 px-6 py-16 text-center">
            <div className="flex size-16 items-center justify-center rounded-2xl bg-muted text-muted-foreground">
                <Inbox className="size-8" />
            </div>

            <h2 className="text-lg font-bold"> {title}</h2>
            <p className="max-w-sm text-sm leading-7 text-muted-foreground">{description}</p>
        </div>
    )
}