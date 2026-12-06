import type { ReactNode } from "react";

interface IPageHeaderProps{
    title:string;
    description:string;
    action?: ReactNode
}

export default function PageHeader({title,description,action}:IPageHeaderProps) {
  return (
    <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
        <div className="space-y-2">
             <h1 className="text-2xl font-extrabold tracking-tight sm:text-3xl">{title}</h1>
             <p className="text-sm leading-7 text-muted-foreground">{description}</p>
        </div>

        {action && (<div className="shrink-0">{action}</div>)}

    </div>
  )
}
