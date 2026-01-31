<script>
    import { onMount, afterUpdate } from "svelte";
    import MessageBubble from "./MessageBubble.svelte";

    export let agentType = "manual";

    let messages = [
        {
            role: "assistant",
            content:
                "Hello! I am your AI Research Assistant. How can I help you today?",
        },
    ];
    let userInput = "";
    let isLoading = false;
    let chatContainer;

    async function sendMessage() {
        if (!userInput.trim() || isLoading) return;

        const userMsg = { role: "user", content: userInput };
        messages = [...messages, userMsg];
        const currentInput = userInput;
        userInput = "";
        isLoading = true;

        try {
            const response = await fetch("http://localhost:8000/api/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({
                    message: currentInput,
                    agent_type: agentType,
                }),
            });

            if (!response.ok) {
                throw new Error("Network response was not ok");
            }

            const data = await response.json();

            // In a real app, we might parse the "Thought Process" out of the response
            // if the backend sends it separately. For now, we just show the final text,
            // or we can parse the ReAct log if it's included in the string.
            // But for this demo, the backend ManualAgent returns the final answer,
            // and we might want to expose the logs.
            // Let's assume the backend *could* return logs in the future.

            messages = [
                ...messages,
                {
                    role: "assistant",
                    content: data.response,
                    agentType: data.agent_type,
                },
            ];
        } catch (error) {
            messages = [
                ...messages,
                { role: "error", content: `Error: ${error.message}` },
            ];
        } finally {
            isLoading = false;
        }
    }

    afterUpdate(() => {
        if (chatContainer) {
            chatContainer.scrollTop = chatContainer.scrollHeight;
        }
    });
</script>

<div class="flex flex-col h-full bg-gray-50">
    <!-- Messages List -->
    <div bind:this={chatContainer} class="flex-1 overflow-y-auto p-4 space-y-4">
        {#each messages as msg}
            <MessageBubble {msg} />
        {/each}

        {#if isLoading}
            <div class="flex justify-start">
                <div
                    class="bg-gray-200 text-gray-500 rounded-lg py-2 px-4 text-sm animate-pulse"
                >
                    Thinking...
                </div>
            </div>
        {/if}
    </div>

    <!-- Input Area -->
    <div class="bg-white border-t p-4">
        <form on:submit|preventDefault={sendMessage} class="flex space-x-2">
            <input
                type="text"
                bind:value={userInput}
                class="flex-1 border rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="Type your query..."
            />
            <button
                type="submit"
                class="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 disabled:opacity-50 transition"
                disabled={isLoading}
            >
                Send
            </button>
        </form>
    </div>
</div>
