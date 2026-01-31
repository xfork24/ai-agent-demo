<script>
    export let msg;

    let showDetails = false;

    // Basic heuristic to detect if the content contains ReAct logs (e.g., "Thought:", "Action:")
    // If we change the backend to return structured logs, this would be cleaner.
    // For now, let's treat the whole content as the message, but if it has "Thought:",
    // we could format it.

    // However, the *ManualAgent* in the backend currently returns the *Final Answer* string mostly,
    // OR the logs if we change `run` to return everything.
    // Let's assume for a better "Agent" demo, we might want to see the reasoning.
    // I will check if I should update the backend to return full logs later.
    // For now, basic bubble.

    const isUser = msg.role === "user";
    const isError = msg.role === "error";
</script>

<div class="flex {isUser ? 'justify-end' : 'justify-start'}">
    <div
        class="max-w-[80%] {isUser
            ? 'bg-blue-600 text-white'
            : isError
              ? 'bg-red-100 text-red-700'
              : 'bg-white border text-gray-800'} rounded-lg shadow-sm overflow-hidden"
    >
        <div class="p-3 whitespace-pre-wrap text-sm leading-relaxed">
            {msg.content}
        </div>

        {#if !isUser && !isError && msg.logs}
            <!-- Future: collapsible thought process -->
            <div class="bg-gray-50 border-t p-2 text-xs text-gray-500">
                <button
                    on:click={() => (showDetails = !showDetails)}
                    class="underline"
                >
                    {showDetails ? "Hide" : "Show"} Thinking Process
                </button>
                {#if showDetails}
                    <pre class="mt-2 whitespace-pre-wrap">{msg.logs}</pre>
                {/if}
            </div>
        {/if}
    </div>
</div>
