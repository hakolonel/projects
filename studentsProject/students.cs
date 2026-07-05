using System;

public class Student
{
    private string studentName;
    private int studentId;
    private int age;

    public Student(string studentName, int studentId, int age)
    {
        this.studentName = studentName;
        this.studentId = studentId;
        this.age = age;
    }
    
    public string getStudentName() { return studentName; }
    public void setStudentName(string studentName) { this.studentName = studentName; }

    public int getStudentId() { return studentId; }
    public void setStudentId(int studentId) {  this.studentId = studentId; }

    public int getAge() { return age; }
    public void setAge(int age) { this.age = age; }

    public virtual void DisplayInformation()
    {
        Console.WriteLine("name: " + studentName);
        Console.WriteLine("id: " + studentId);
        Console.WriteLine("age: " + age);
    }
    public Tuple<string, int, int> GetStudentInfo()
    {
        return new Tuple<string, int, int>(studentName, studentId, age);
    }
}
public interface IPerson
{
    void DisplayInformation();
}
public class CollegeStudent : Student
{
    private string major;
    private int avg;

    public CollegeStudent(string studentName, int studentId, int age, string major, int avg) : base(studentName, studentId, age)
    {
        this.major = major;
        this.avg = avg;
    }

    public string getMajor() { return major; }
    public void setMajor(string major) {  this.major = major; }

    public int getAvg() { return avg; }
    public void setAvg(int avg) { this.avg = avg; }

    public override void DisplayInformation()
    {
        base.DisplayInformation();
        Console.WriteLine("major: "+major);
        Console.WriteLine("avg: " + avg);

    }
}
public class program
{
    public static void Main()
    {
        Student student1 = new Student("john", 123, 12);
        Student student2 = new Student("yoram", 140, 22);
        Student student3 = new CollegeStudent("morgan", 160, 21, "math", 86);
        CollegeStudent student4 = new CollegeStudent("gal", 149, 21, "philosophy", 81);

        student4.setAvg(84);
        student4.DisplayInformation();

            }
}