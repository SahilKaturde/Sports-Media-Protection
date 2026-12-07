
import { useEffect, useState } from "react";

function App() {

  // Store the response received from FastAPI
  const [backendData, setBackendData] = useState(null);

  // Track whether the request is running
  const [loading, setLoading] = useState(true);

  // Store errors if the request fails
  const [error, setError] = useState(null);


  // Get backend URL from frontend/.env
  const API_URL = import.meta.env.VITE_API_BASE_URL;


  // Execute the API request when component loads
  useEffect(() => {

    async function fetchBackendData() {

      try {

        setLoading(true);
        setError(null);

        // Send GET request to FastAPI
        const response = await fetch(
          `${API_URL}/api/health`
        );

        // Check HTTP response status
        if (!response.ok) {
          throw new Error("Backend request failed");
        }

        // Convert JSON response into JavaScript object
        const result = await response.json();

        // Store the response in React state
        setBackendData(result);

      } catch (err) {

        // Handle request errors
        setError(err.message);

      } finally {

        // Stop loading indicator
        setLoading(false);

      }
    }

    fetchBackendData();

  }, []);


  return (
    <main className="min-h-screen bg-slate-950 text-white flex items-center justify-center">

      <div className="text-center space-y-5 p-8">

        <p className="text-blue-400 tracking-widest">
          SPORTS GUARDIAN
        </p>

        <h1 className="text-4xl font-bold">
          Backend Connection
        </h1>

        {loading && (
          <p className="text-yellow-400">
            Connecting to backend...
          </p>
        )}

        {backendData && (
          <div className="bg-green-500/10 border border-green-500/30 rounded-xl p-5">

            <p className="text-green-400 font-semibold">
              Backend connected successfully!
            </p>

            <pre className="text-left text-sm text-slate-300 mt-4">
              {JSON.stringify(backendData, null, 2)}
            </pre>

          </div>
        )}

        {error && (
          <p className="text-red-400">
            Connection failed: {error}
          </p>
        )}

      </div>

    </main>
  );
}

export default App;
