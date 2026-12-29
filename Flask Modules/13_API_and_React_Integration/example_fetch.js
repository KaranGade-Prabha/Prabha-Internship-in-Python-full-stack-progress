async function loadTasks() {
  const response = await fetch("http://127.0.0.1:5000/api/tasks");
  if (!response.ok) throw new Error("API request failed");
  const result = await response.json();
  console.log(result.data);
}
loadTasks();
