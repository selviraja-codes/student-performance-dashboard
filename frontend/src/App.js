import { useEffect, useState } from "react";
import axios from "axios";

function App() {
  const [students, setStudents] = useState([]);

  useEffect(() => {
    axios.get("http://127.0.0.1:5000/students")
      .then(res => setStudents(res.data))
      .catch(err => console.log(err));
  }, []);

  return (
    <div>
      <h1>Student Dashboard</h1>
      <ul>
        {students.map(s => (
          <li key={s.id}>
            {s.gender} - Math: {s.math_score}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;