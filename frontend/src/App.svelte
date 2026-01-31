<script>
  import ChatWindow from './lib/ChatWindow.svelte';
  import { onMount } from 'svelte';

  let agentType = 'manual'; // manual | graph
</script>

<main class="min-h-screen bg-gray-100 flex flex-col items-center py-10">
  <div class="w-full max-w-4xl bg-white shadow-xl rounded-lg overflow-hidden flex flex-col h-[80vh]">
    
    <!-- Header -->
    <header class="bg-blue-600 text-white p-4 flex justify-between items-center">
      <h1 class="text-xl font-bold">AI Research Assistant</h1>
      
      <div class="flex items-center space-x-2 bg-blue-700 px-3 py-1 rounded">
        <span class="text-sm font-medium">Backend:</span>
        <select 
          bind:value={agentType} 
          class="bg-blue-800 text-white text-sm border-none rounded focus:ring-0 cursor-pointer"
        >
          <option value="manual">Manual Agent (Python Loop)</option>
          <option value="graph">LangGraph Agent</option>
        </select>
      </div>
    </header>

    <!-- Chat Area -->
    <div class="flex-1 overflow-hidden">
      <ChatWindow {agentType} />
    </div>

  </div>
</main>

<style>
</style>
